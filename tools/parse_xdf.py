#!/usr/bin/env python3
"""
Parse a TunerPro XDF into JSON.

Usage:
    python3 -I parse_xdf.py <file.xdf> [out.json]

Every item (XDFTABLE, XDFCONSTANT, XDFFLAG, XDFPATCH) becomes one record:

    kind         table | constant | flag | patch
    id           uniqueid (hex string)
    title, description, categories (names, resolved via CATEGORYMEM)
    address      file offset (mmedaddress + BASEOFFSET), hex string
    xdf_address  raw mmedaddress as written in the XDF
    bits         element size in bits; signed; endian ("le" / "be")
    rows, cols   table dimensions (z axis)
    math         conversion equation (X = raw value)
    units, decimals, min, max, outputtype
    axes         {"x": {...}, "y": {...}}: count, units, math, and one of
                 link (axis item id + title), address (embedded axis data),
                 labels (fixed label values)
    mask         (flag) bit mask
    entries      (patch) [{name, address, size, patch, base}]

mmedtypeflags: 0x01 signed, 0x02 LSB-first (little-endian), 0x04 column-major.
CATEGORYMEM category = CATEGORY index + 1 (TunerPro convention).
"""
import json
import sys
import xml.etree.ElementTree as ET
from pathlib import Path


def ival(s, default=None):
    if s is None or s == "":
        return default
    s = s.strip()
    return int(s, 16) if s.lower().startswith("0x") else int(float(s))


def fval(s):
    try:
        return float(s)
    except (TypeError, ValueError):
        return None


def text(el, tag):
    t = el.find(tag)
    return t.text.strip() if t is not None and t.text else None


def hx(v):
    return None if v is None else f"0x{v:05X}"


class Xdf:
    def __init__(self, path):
        raw = Path(path).read_bytes().decode("latin-1")
        self.root = ET.fromstring(raw[raw.index("<XDFFORMAT"):])
        hdr = self.root.find("XDFHEADER")
        bo = hdr.find("BASEOFFSET")
        self.base = ival(bo.get("offset"), 0) if bo is not None else 0
        if bo is not None and bo.get("subtract") not in (None, "0"):
            self.base = -self.base
        d = hdr.find("DEFAULTS")
        self.def_bits = ival(d.get("datasizeinbits"), 8) if d is not None else 8
        self.def_signed = d is not None and d.get("signed") == "1"
        self.def_lsb = d is not None and d.get("lsbfirst") == "1"
        self.header = {
            "title": text(hdr, "deftitle"),
            "version": text(hdr, "fileversion"),
            "author": text(hdr, "author"),
            "description": text(hdr, "description"),
            "base_offset": hx(self.base),
            "region_size": hx(ival(hdr.find("REGION").get("size"))) if hdr.find("REGION") is not None else None,
            "written": raw[:raw.index("<XDFFORMAT")].strip().strip("<!->").replace("Written", "").strip(),
        }
        self.cats = {ival(c.get("index")) + 1: c.get("name") for c in hdr.findall("CATEGORY")}
        self.titles = {}
        for el in self.root:
            if el.get("uniqueid"):
                self.titles[ival(el.get("uniqueid"))] = text(el, "title")

    # -- helpers ----------------------------------------------------------
    def categories(self, el):
        return [self.cats.get(ival(c.get("category")), f"#{c.get('category')}")
                for c in el.findall("CATEGORYMEM")]

    def math(self, el):
        m = el.find("MATH")
        return m.get("equation") if m is not None else None

    def data(self, ed):
        """Decode an EMBEDDEDDATA element."""
        if ed is None:
            return {}
        tf = ed.get("mmedtypeflags")
        flags = ival(tf) if tf is not None else None
        signed = bool(flags & 1) if flags is not None else self.def_signed
        lsb = bool(flags & 2) if flags is not None else self.def_lsb
        out = {"bits": ival(ed.get("mmedelementsizebits"), self.def_bits),
               "signed": signed, "endian": "le" if lsb else "be"}
        if flags is not None and flags & 4:
            out["column_major"] = True
        a = ed.get("mmedaddress")
        if a is not None:
            out["xdf_address"] = hx(ival(a))
            out["address"] = hx(ival(a) + self.base)
        for k, name in (("mmedrowcount", "rows"), ("mmedcolcount", "cols")):
            if ed.get(k) is not None:
                out[name] = ival(ed.get(k))
        for k, name in (("mmedmajorstridebits", "major_stride_bits"),
                        ("mmedminorstridebits", "minor_stride_bits")):
            v = ival(ed.get(k), 0)
            if v not in (0, -32):  # -32 is TunerPro's "not applicable" for label axes
                out[name] = v
        return out

    def common(self, el, kind):
        r = {"kind": kind, "id": el.get("uniqueid"), "title": text(el, "title"),
             "description": text(el, "description"), "categories": self.categories(el)}
        return r

    def scalar_meta(self, el, r):
        for tag, key in (("units", "units"),):
            v = text(el, tag)
            if v and v != "-":
                r[key] = v
        dp = text(el, "decimalpl")
        if dp is not None:
            r["decimals"] = ival(dp)
        for tag in ("min", "max", "rangelow", "rangehigh"):
            v = fval(text(el, tag))
            if v is not None:
                r[tag] = v
        ot = text(el, "outputtype")
        if ot is not None:
            r["outputtype"] = ival(ot)
        r["math"] = self.math(el)

    def axis(self, ax):
        a = {"count": ival(text(ax, "indexcount"), 1)}
        u = text(ax, "units")
        if u and u != "-":
            a["units"] = u
        ei = ax.find("embedinfo")
        ed = ax.find("EMBEDDEDDATA")
        link = ival(ei.get("linkobjid")) if ei is not None and ei.get("linkobjid") else None
        if link is not None:
            a["link"] = f"0x{link:X}"
            a["link_title"] = self.titles.get(link)
        elif ed is not None and ed.get("mmedaddress") is not None:
            a.update({k: v for k, v in self.data(ed).items() if k in ("address", "xdf_address", "bits", "signed", "endian")})
        else:
            labels = [l.get("value") for l in sorted(ax.findall("LABEL"), key=lambda l: ival(l.get("index")))]
            if labels and any(labels):
                a["labels"] = labels
        m = self.math(ax)
        if m and m != "X":
            a["math"] = m
        return a

    # -- item kinds ---------------------------------------------------------
    def table(self, el):
        r = self.common(el, "table")
        axes = {ax.get("id"): ax for ax in el.findall("XDFAXIS")}
        z = axes.get("z")
        d = self.data(z.find("EMBEDDEDDATA")) if z is not None else {}
        r.update(d)
        r.setdefault("rows", 1)
        r.setdefault("cols", 1)
        if z is not None:
            self.scalar_meta(z, r)
        r["axes"] = {k: self.axis(axes[k]) for k in ("x", "y") if k in axes}
        return r

    def constant(self, el):
        r = self.common(el, "constant")
        r.update(self.data(el.find("EMBEDDEDDATA")))
        self.scalar_meta(el, r)
        return r

    def flag(self, el):
        r = self.common(el, "flag")
        r.update(self.data(el.find("EMBEDDEDDATA")))
        r["mask"] = text(el, "mask")
        return r

    def patch(self, el):
        r = self.common(el, "patch")
        r["entries"] = []
        for e in el.findall("XDFPATCHENTRY"):
            a = ival(e.get("address"))
            r["entries"].append({"name": e.get("name"), "address": hx(a + self.base),
                                 "size": ival(e.get("datasize")),
                                 "patch": e.get("patchdata"), "base": e.get("basedata")})
        return r

    def items(self):
        fn = {"XDFTABLE": self.table, "XDFCONSTANT": self.constant,
              "XDFFLAG": self.flag, "XDFPATCH": self.patch}
        out = []
        for el in self.root:
            if el.tag in fn:
                r = fn[el.tag](el)
                out.append({k: v for k, v in r.items() if v not in (None, [], {})})
        return out


def parse(path):
    x = Xdf(path)
    items = x.items()
    counts = {}
    for it in items:
        counts[it["kind"]] = counts.get(it["kind"], 0) + 1
    percat = {}
    for it in items:
        for c in it.get("categories", []) or ["(none)"]:
            percat[c] = percat.get(c, 0) + 1
    return {"source": Path(path).name, "header": x.header,
            "categories": list(x.cats.values()), "counts": counts,
            "items_per_category": dict(sorted(percat.items())), "items": items}


def main(argv):
    if len(argv) not in (2, 3):
        raise SystemExit(__doc__)
    doc = parse(argv[1])
    s = json.dumps(doc, indent=1, ensure_ascii=False)
    if len(argv) == 3:
        Path(argv[2]).write_text(s + "\n", encoding="utf-8")
        print(f"{argv[2]}: {doc['counts']}")
    else:
        print(s)


if __name__ == "__main__":
    main(sys.argv)
