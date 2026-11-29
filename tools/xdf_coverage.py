#!/usr/bin/env python3
"""Compare a TunerPro XDF with the calibration references found in code.

Inputs: data/code_refs.json (from tools/c166_analysis.py) and an XDF.
Needs no disassembler, only the JSON (and optionally the BIN, to tell erased
0xFF bytes apart).  Run with `python3 -I`.

  python3 -I tools/xdf_coverage.py --refs data/code_refs.json \
      --xdf Siemens_MS43_430069_512K.xdf --bin <430069.bin> --out data/coverage.json

Address convention: TunerPro BASEOFFSET (offset=0x70000, subtract=0) is added
to every mmedaddress, giving file offsets in the 512 KB image.
"""

import argparse
import bisect
import json
import os
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict

CAL_LO, CAL_HI = 0x70000, 0x80000


def _int(v, d=0):
    if v is None or v == "":
        return d
    return int(v, 0)


# ---------------------------------------------------------------------------
# XDF parsing

def parse_xdf(path):
    # TunerPro files are often latin-1 with an XML comment header
    raw = open(path, "rb").read().decode("latin-1")
    root = ET.fromstring(raw[raw.index("<XDFFORMAT"):])
    hdr = root.find("XDFHEADER")
    base = 0
    bo = hdr.find("BASEOFFSET") if hdr is not None else None
    if bo is not None:
        off = _int(bo.get("offset"))
        base = -off if bo.get("subtract", "0") == "1" else off
    cats = {}
    if hdr is not None:
        for c in hdr.findall("CATEGORY"):
            cats[_int(c.get("index"))] = c.get("name")
    items = []
    by_uid = {}

    def cat_names(el):
        out = []
        for cm in el.findall("CATEGORYMEM"):
            out.append(_int(cm.get("category")) - 1)
        # CATEGORYMEM category = CATEGORY index + 1
        return [cats[ci] for ci in out if ci in cats]

    for el in root:
        tag = el.tag
        if tag not in ("XDFTABLE", "XDFCONSTANT", "XDFFLAG", "XDFPATCH"):
            continue
        uid = _int(el.get("uniqueid"))
        title = (el.findtext("title") or "").strip()
        it = {"uid": uid, "type": tag[3:].lower(), "title": title,
              "desc": (el.findtext("description") or "").strip()[:160],
              "categories": cat_names(el)}
        if tag == "XDFTABLE":
            axes = {}
            for ax in el.findall("XDFAXIS"):
                aid = ax.get("id")
                ed = ax.find("EMBEDDEDDATA")
                a = {"count": _int(ax.findtext("indexcount"), 0)}
                if ed is not None:
                    a["elem"] = _int(ed.get("mmedelementsizebits"), 8) // 8
                    a["flags"] = _int(ed.get("mmedtypeflags"), 0)
                    if ed.get("mmedaddress") is not None:
                        a["addr"] = _int(ed.get("mmedaddress")) + base
                    a["rows"] = _int(ed.get("mmedrowcount"), 1)
                    a["cols"] = _int(ed.get("mmedcolcount"), 1)
                    a["major"] = _int(ed.get("mmedmajorstridebits"), 0)
                ei = ax.find("embedinfo")
                if ei is not None and ei.get("linkobjid"):
                    a["link"] = _int(ei.get("linkobjid"))
                    a["linktype"] = _int(ei.get("type"))
                axes[aid] = a
            z = axes.get("z", {})
            if "addr" not in z:
                continue
            it.update(addr=z["addr"], elem=z.get("elem", 1), rows=z.get("rows", 1),
                      cols=z.get("cols", 1), flags=z.get("flags", 0),
                      x=axes.get("x", {}), y=axes.get("y", {}))
            it["size"] = it["elem"] * it["rows"] * it["cols"]
        elif tag in ("XDFCONSTANT", "XDFFLAG"):
            ed = el.find("EMBEDDEDDATA")
            if ed is None or ed.get("mmedaddress") is None:
                continue
            it.update(addr=_int(ed.get("mmedaddress")) + base,
                      elem=_int(ed.get("mmedelementsizebits"), 8) // 8,
                      flags=_int(ed.get("mmedtypeflags"), 0))
            it["size"] = it["elem"]
            if tag == "XDFFLAG":
                it["mask"] = el.findtext("mask")
        else:  # XDFPATCH: list of entries
            ents = []
            for pe in el.iter("XDFPATCHENTRY"):
                a = _int(pe.get("address")) + base
                n = _int(pe.get("datasize"), 0)
                ents.append((a, n))
            if not ents:
                continue
            it.update(addr=min(a for a, n in ents), entries=ents,
                      size=max(a + n for a, n in ents) - min(a for a, n in ents), elem=1)
        items.append(it)
        by_uid[uid] = it
    return items, by_uid, base


# ---------------------------------------------------------------------------

class Intervals:
    """Map file offset -> list of item indices covering it."""

    def __init__(self):
        self.cov = defaultdict(list)

    def add(self, lo, n, idx):
        for o in range(lo, lo + max(n, 1)):
            self.cov[o].append(idx)

    def at(self, lo, n):
        s = set()
        for o in range(lo, lo + max(n, 1)):
            s.update(self.cov.get(o, ()))
        return s

    def count(self, lo, n):
        return sum(1 for o in range(lo, lo + max(n, 1)) if o in self.cov)


def fmt(a):
    return "0x%05X" % a


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--refs", required=True)
    ap.add_argument("--xdf", required=True)
    ap.add_argument("--bin")
    ap.add_argument("--out")
    ap.add_argument("--label", default="")
    ap.add_argument("--top", type=int, default=40)
    ap.add_argument("--append-to", help="add a compact result under cross_version[label] of an existing coverage JSON")
    a = ap.parse_args()
    cr = json.load(open(a.refs))
    buf = open(a.bin, "rb").read() if a.bin else None
    items, by_uid, base = parse_xdf(a.xdf)
    res = analyse(cr, items, by_uid, buf)
    res["xdf"] = os.path.basename(a.xdf)
    res["refs_from"] = cr.get("binary")
    res["label"] = a.label
    summary(res)
    if a.out:
        with open(a.out, "w") as fh:
            json.dump(res, fh, indent=1)
    if a.append_to:
        doc = json.load(open(a.append_to))
        cv = doc.setdefault("cross_version", {})
        cv[a.label or res["xdf"]] = {
            "xdf": res["xdf"], "refs_from": res["refs_from"],
            "counts": res["counts"], "byte_coverage": res["byte_coverage"],
            "uncovered_top": res["uncovered"][:a.top],
            "mismatches": res["mismatches"][:a.top],
        }
        with open(a.append_to, "w") as fh:
            json.dump(doc, fh, indent=1)


def analyse(cr, items, by_uid, buf=None):
    # --- XDF byte map (cal area only) ---
    xiv = Intervals()
    cal_items = []
    for i, it in enumerate(items):
        if it["type"] == "patch":
            continue
        if CAL_LO <= it["addr"] < CAL_HI:
            xiv.add(it["addr"], it["size"], i)
            cal_items.append(i)
        # embedded axes also cover bytes
        if it["type"] == "table":
            for ax in ("x", "y"):
                d = it.get(ax) or {}
                if "addr" in d and CAL_LO <= d["addr"] < CAL_HI:
                    xiv.add(d["addr"], d.get("elem", 1) * max(d.get("count", 1), 1), i)

    starts = defaultdict(list)
    for i, it in enumerate(items):
        if it["type"] != "patch":
            starts[it["addr"]].append(i)

    # --- code refs ---
    refs = []
    for k, lst in cr["refs"].items():
        for r in lst:
            r = dict(r)
            r["f"] = int(r["file"], 16)
            if not (CAL_LO <= r["f"] < CAL_HI):
                continue
            refs.append(r)
    civ = Intervals()        # strong refs (known extent)
    weak = Intervals()       # data-pointer / pointer-arg / unknown extent
    for j, r in enumerate(refs):
        if r["kind"] in ("data-pointer", "pointer-arg", "indexed", "near-pointer") or r.get("dims_unknown"):
            weak.add(r["f"], 1, j)
        else:
            civ.add(r["f"], r.get("size", 1), j)

    def names(idxs):
        return sorted(set(items[i]["title"] for i in idxs))[:6]

    xdf_sorted = sorted((items[i]["addr"], i) for i in cal_items)
    xaddrs = [x[0] for x in xdf_sorted]

    def neighbours(f):
        k = bisect.bisect_left(xaddrs, f)
        out = []
        if k > 0:
            out.append(items[xdf_sorted[k - 1][1]]["title"])
        if k < len(xaddrs):
            out.append(items[xdf_sorted[k][1]]["title"])
        return out

    # function -> xdf names it uses (for guessing the role of unknown items)
    func_names = defaultdict(set)
    for r in refs:
        hit = xiv.at(r["f"], r.get("size", 1))
        for fn in r.get("functions", []):
            for i in hit:
                func_names[fn].add(items[i]["title"])

    scalar_at = set(r["f"] for r in refs if r["kind"] == "scalar")
    uncovered, partial, mismatches, matched = [], [], [], []
    for r in refs:
        f = r["f"]
        kind = r["kind"]
        if kind in ("data-pointer",):
            continue
        if kind == "axis":
            e = r.get("elem", 1)
            vals = (f + e, e * r.get("n", 0))          # values after count
            hit = xiv.at(*vals) if vals[1] else xiv.at(f, 1)
            ncov = xiv.count(*vals) if vals[1] else xiv.count(f, 1)
            need = vals[1] or 1
            exact = [i for i in starts.get(f + e, []) + starts.get(f, [])]
        else:
            sz = r.get("size", 1)
            hit = xiv.at(f, sz)
            ncov = xiv.count(f, sz)
            need = sz
            exact = starts.get(f, [])
        rec = {"file": fmt(f), "kind": kind, "size": r.get("size"),
               "elem": r.get("elem"), "n": r.get("n"), "nx": r.get("nx"),
               "ny": r.get("ny"), "code": r["code"][:6],
               "functions": r.get("functions", [])[:4],
               "routines": r.get("routines", [])}
        rec = {k: v for k, v in rec.items() if v not in (None, [], "")}
        if not hit:
            fn_hint = set()
            for fn in r.get("functions", []):
                fn_hint |= func_names.get(fn, set())
            rec["neighbours"] = neighbours(f)
            rec["same_function_uses"] = sorted(fn_hint)[:8]
            uncovered.append(rec)
            continue
        if ncov < need:
            rec["covered_bytes"] = ncov
            rec["xdf"] = names(hit)
            partial.append(rec)
        # size / dims checks against exact-start XDF items
        for i in exact or []:
            it = items[i]
            issues = []
            if kind in ("map", "curve") and it["type"] == "table" and r.get("nx"):
                code_n = r["nx"] * r.get("ny", 1)
                xn = it["rows"] * it["cols"]
                if it["elem"] != r.get("elem"):
                    issues.append("elem xdf=%d code=%d" % (it["elem"], r["elem"]))
                if xn != code_n:
                    issues.append("count xdf=%dx%d code=%dx%d" % (it["rows"], it["cols"], r["nx"], r.get("ny", 1)))
                elif kind == "map" and (it["rows"], it["cols"]) != (r["nx"], r["ny"]):
                    if (it["rows"], it["cols"]) == (r["ny"], r["nx"]):
                        issues.append("orientation xdf=%dx%d code X-major %dx%d (transposed)"
                                      % (it["rows"], it["cols"], r["nx"], r["ny"]))
                    else:
                        issues.append("shape xdf=%dx%d code=%dx%d" % (it["rows"], it["cols"], r["nx"], r["ny"]))
                # axis links
                for code_ax, xdf_ax in (("x_axis", "y"), ("y_axis", "x")):
                    ca = r.get(code_ax)
                    if not ca:
                        continue
                    ca = int(ca, 16)
                    d = it.get(xdf_ax) or {}
                    la = None
                    if "link" in d and d["link"] in by_uid:
                        la = by_uid[d["link"]].get("addr")
                    elif "addr" in d:
                        la = d["addr"]
                    if la is not None and la not in (ca, ca + 1, ca + 2):
                        alt = "x" if xdf_ax == "y" else "y"
                        d2 = it.get(alt) or {}
                        la2 = by_uid[d2["link"]].get("addr") if "link" in d2 and d2["link"] in by_uid else d2.get("addr")
                        if la2 in (ca, ca + 1, ca + 2):
                            continue   # transposed table, axes consistently swapped
                        issues.append("%s: code %s, xdf %s-axis %s" % (code_ax, fmt(ca), xdf_ax, fmt(la)))
            elif kind == "axis" and it["type"] == "table":
                xn = it["rows"] * it["cols"]
                if it["elem"] != r.get("elem"):
                    issues.append("elem xdf=%d code=%d" % (it["elem"], r.get("elem")))
                if xn != r.get("n") and not (it["addr"] == f and xn == r.get("n", 0) + 1):
                    issues.append("count xdf=%d code=%d" % (xn, r.get("n")))
            elif kind == "scalar":
                if it["type"] in ("constant", "flag") and it["elem"] != r.get("size"):
                    rs = r.get("size")
                    if it["elem"] == 4 and rs == 2 and (f + 2) in scalar_at:
                        pass   # 32-bit value read as two words
                    elif it["elem"] == 2 and rs == 1 and (f + 1) in scalar_at:
                        pass   # word read bytewise
                    elif it["elem"] > (rs or 0):
                        issues.append("size xdf=%d code=%d (code reads only part)" % (it["elem"], rs))
                    else:
                        issues.append("size xdf=%d code=%d (code reads more)" % (it["elem"], rs))
            if issues:
                mm = dict(rec)
                mm["xdf_title"] = it["title"]
                mm["xdf_type"] = it["type"]
                mm["xdf_shape"] = "%dx%d e%d" % (it.get("rows", 1), it.get("cols", 1), it["elem"])
                mm["issues"] = issues
                mismatches.append(mm)
        matched.append(rec)

    # --- (b) XDF items with no code reference ---
    unref, weak_only = [], []
    for i in cal_items:
        it = items[i]
        lo, n = it["addr"], it["size"]
        rng = (lo, n)
        if civ.at(*rng) or civ.at(lo - 2, 2):   # axis count header precedes values
            continue
        rec = {"title": it["title"], "type": it["type"], "file": fmt(lo), "size": n,
               "categories": it.get("categories", [])[:2]}
        if weak.at(*rng):
            weak_only.append(rec)
        else:
            unref.append(rec)

    # --- (d) byte coverage ---
    xb = set(xiv.cov)
    cb = set(civ.cov)
    wb = set(weak.cov)
    tot = CAL_HI - CAL_LO
    nonff = set(o for o in range(CAL_LO, CAL_HI) if buf is None or buf[o] != 0xFF)
    def cnt(s):
        return {"bytes": len(s), "non_ff": len(s & nonff)}
    both = xb & cb
    cov = {
        "cal_area": "0x70000-0x7FFFF", "total": tot, "non_ff": len(nonff),
        "xdf": cnt(xb), "code": cnt(cb), "xdf_and_code": cnt(both),
        "xdf_only": cnt(xb - cb), "code_only": cnt(cb - xb),
        "neither": cnt(set(range(CAL_LO, CAL_HI)) - xb - cb),
        "neither_but_weak_pointer": cnt(wb - xb - cb),
    }
    kinds = Counter(r["kind"] for r in uncovered)
    uncovered.sort(key=lambda r: (-(r.get("size") or 1), r["file"]))
    return {
        "counts": {
            "xdf_items": len(items), "xdf_items_in_cal": len(cal_items),
            "code_refs_in_cal": len(refs),
            "code_refs_strong": sum(1 for r in refs if r["kind"] not in ("data-pointer", "pointer-arg", "indexed", "near-pointer")),
            "uncovered": len(uncovered), "uncovered_by_kind": dict(kinds),
            "uncovered_bytes": sum(r.get("size") or 1 for r in uncovered),
            "partially_covered": len(partial), "mismatches": len(mismatches),
            "xdf_unreferenced": len(unref), "xdf_weak_only": len(weak_only),
        },
        "byte_coverage": cov,
        "uncovered": uncovered,
        "partially_covered": partial,
        "mismatches": mismatches,
        "xdf_unreferenced": unref,
        "xdf_only_weak_refs": weak_only,
    }


def summary(res):
    c = res["counts"]
    print(json.dumps(c, indent=1))
    print(json.dumps(res["byte_coverage"], indent=1))


if __name__ == "__main__":
    main()
