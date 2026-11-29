#!/usr/bin/env python3
"""Rebase the MS4x 430069 XDF onto another MS43 program of the same family
(here 430066), placing every item by evidence.  Run with `python3 -I`.

  python3 -I tools/rebase_xdf.py build --bin69 A.bin --bin66 B.bin \
        --xdf 430069_512K.xdf [--c166dis DIR] [--label "private 430066 read"] \
        --map data/xdf_430066_map.json \
        --out512 docs/public/xdf/Siemens_MS43_430066_512K_rebased.xdf \
        --out64  docs/public/xdf/Siemens_MS43_430066_64K_rebased.xdf \
        [--scratch research/2026-11-29/rebase]

  python3 -I tools/rebase_xdf.py check --bin66 B.bin --map data/xdf_430066_map.json \
        --out512 ... --out64 ... [--xdf 430069_512K.xdf --bin69 A.bin]

Method (`build`):
 1. Both programs are disassembled and their calibration references
    extracted with tools/c166_analysis.py (lookup call sites with the
    far pointers / descriptors they pass, DPP0 scalar reads, ...).
 2. The two instruction streams (program segments 9..14, in address order)
    are aligned with difflib over tokens where every immediate >= 0x100,
    every DPP0/DPP1 memory operand (< 0x8000), every [Rn+#disp] >= 0x100 and
    every code target outside the shared lookup library is masked, as are
    all immediates moved into the argument registers R12..R15.  This is run
    twice (RAM/SFR operands kept / masked); conflicting pairs are dropped,
    pairs found by one tokenisation only never count as a long run.
 3. Calibration references at matched call sites are paired by kind (and,
    for lookups, by role: table, X axis, Y axis).  Each pair is one vote
    "430069 cal address -> 430066 cal address".  Fault-path records in
    the program constants (id + four DTC-word pointers) are paired by id.
 4. XDF locations (each item's data address plus every embedded axis
    address; linked axis tables are items of their own) are placed by:
      code     a paired reference at the item, inside it, or at its axis
               count prefix (strongest);
      segment  between two placed neighbours with the same shift;
      gap      between neighbours with different shifts, choosing the one
               candidate shift where the 430069 bytes reappear unchanged;
      pattern  unique byte match inside the window allowed by the
               neighbours (last resort).
    Every candidate must pass the struct check: axis/table count prefix
    preserved, monotone axes stay monotone, inside the calibration.
 5. Items with low confidence, failed checks, or a linked axis that could
    not be placed are left out of the XDF and listed.
"""
import argparse
import ast
import bisect
import collections
import difflib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import c166_analysis as ca  # noqa: E402
import parse_xdf  # noqa: E402

CAL_LO, CAL_HI = 0x70000, 0x80000
XDF_BASE = 0x70000            # 512K XDF BASEOFFSET; 64K XDF uses 0
LIB = (0x0D0000, 0x0D1100)    # shared lookup library (identical in both)
PROG = (0x090000, 0x0F0000)
MIN_BLOCK_HIGH = 6            # matched instruction run needed for a "high" code pair
# reference kinds whose "pointer" may be a coincidental register value or an
# array base (extent unknown): never sufficient on their own for "high"
WEAK_KINDS = ("indexed", "pointer-arg")
METHOD_RANK = {"code": 0, "pattern": 1, "segment": 2, "gap": 3}


def log(*a):
    print(*a, file=sys.stderr)


# --------------------------------------------------------------------------
# 1. analysis
def analyse(path):
    buf = open(path, "rb").read()
    an = ca.Analysis(buf, log=lambda *a: None)
    an.walk()
    refs = ca.extract(an)
    return buf, an, refs


# --------------------------------------------------------------------------
# 2. code alignment
def token(ins, keep_ram=True):
    t = [ins.mnem]
    if ins.targets and ins.flow in ("call", "jmp", "cjmp"):
        tg = ins.targets[0]
        t.append("L%X" % tg if LIB[0] <= tg < LIB[1] else "T")
        if ins.mnem in ("CALLS", "JMPS", "CALLA", "CALLR", "JMPA", "JMPR"):
            if ins.cond is not None:
                t.append(str(ins.cond))
            return "|".join(t)
    # immediates moved into the argument registers R12..R15 are (parts of)
    # lookup pointers, so even small values (offset #0, page #0x1E) differ
    arg = ins.mnem == "MOV" and ins.ops and ins.ops[0][0] == "r" and ins.ops[0][1] >= 12
    for o in ins.ops:
        k = o[0]
        if k == "mem":
            t.append("M" if o[1] < 0x8000 or not keep_ram else "m%X" % o[1])
        elif k == "imm":
            t.append("I" if o[1] >= 0x100 or arg else "i%X" % o[1])
        elif k == "ind":
            d = o[3] if len(o) > 3 else ""
            t.append("[%d%s%s]" % (o[1], o[2], "D" if isinstance(d, int) and d >= 0x100 else d))
        elif k == "code":
            t.append("T")
        elif k in ("bit", "bitoff") and not keep_ram:
            t.append(k)
        else:
            t.append(repr(o))
    return "|".join(t)


def _align(pa, pb, ta, tb):
    sm = difflib.SequenceMatcher(None, ta, tb, autojunk=False)
    pcmap = {}
    blocks = sm.get_matching_blocks()
    for m in blocks:
        for k in range(m.size):
            pcmap[pa[m.a + k]] = (pb[m.b + k], m.size)
    return pcmap, blocks


def align_code(an69, an66):
    """Two alignments: RAM/SFR operands kept, and RAM/SFR operands masked
    (RAM variables move between the builds, which can pull runs of
    repetitive code off by one).  Only pairs both agree on are used."""
    pa = [p for p in sorted(an69.w.insns) if PROG[0] <= p < PROG[1]]
    pb = [p for p in sorted(an66.w.insns) if PROG[0] <= p < PROG[1]]
    maps = []
    stats = {"insns_430069": len(pa), "insns_430066": len(pb)}
    for keep in (True, False):
        ta = [token(an69.w.insns[p], keep) for p in pa]
        tb = [token(an66.w.insns[p], keep) for p in pb]
        m, blocks = _align(pa, pb, ta, tb)
        maps.append(m)
        stats["matched_insns_%s" % ("ram_kept" if keep else "ram_masked")] = sum(b.size for b in blocks)
    pcmap = {}
    single = conflict = 0
    for pc in set(maps[0]) | set(maps[1]):
        a, b = maps[0].get(pc), maps[1].get(pc)
        if a and b:
            if a[0] == b[0]:
                pcmap[pc] = (a[0], min(a[1], b[1]))
            else:
                conflict += 1
        else:
            # matched by one tokenisation only (e.g. RAM operands moved):
            # usable, but never counts as a long run
            q, n = a or b
            pcmap[pc] = (q, min(n, MIN_BLOCK_HIGH - 1))
            single += 1
    stats["matched_insns_agreed"] = len(pcmap) - single
    stats["matched_insns_one_tokenisation_only"] = single
    stats["matched_insns_conflicting_dropped"] = conflict
    return pcmap, stats


# --------------------------------------------------------------------------
# 3. reference pairing
def ref_index(refs):
    idx = collections.defaultdict(list)
    for (f, kind), it in refs.items.items():
        for pc in it["code"]:
            idx[pc].append((kind, f, it))
    return idx


def pair_refs(refs69, refs66, pcmap):
    i69, i66 = ref_index(refs69), ref_index(refs66)
    votes = collections.defaultdict(list)   # f69 -> [(f66, kind, pc69, pc66, blk, shape_ok)]
    st = collections.Counter()

    def vote(f69, f66, kind, pc69, pc66, blk, it69=None, it66=None):
        shape = None
        if it69 is not None and it66 is not None and "nx" in it69 and "nx" in it66:
            shape = (it69.get("nx"), it69.get("ny")) == (it66.get("nx"), it66.get("ny"))
        if kind == "axis" and it69 is not None and it66 is not None:
            shape = it69.get("n") == it66.get("n")
        votes[f69].append((f66, kind, pc69, pc66, blk, shape))
        st["pairs"] += 1

    for pc69, L69 in i69.items():
        m = pcmap.get(pc69)
        if m is None:
            st["sites_unmatched"] += 1
            continue
        pc66, blk = m
        L66 = i66.get(pc66, [])
        st["sites_matched"] += 1
        g69 = collections.defaultdict(list)
        g66 = collections.defaultdict(list)
        for k, f, it in L69:
            g69[k].append((f, it))
        for k, f, it in L66:
            g66[k].append((f, it))
        used_axes69, used_axes66 = set(), set()
        for k in ("map", "curve"):
            if len(g69.get(k, ())) == 1 and len(g66.get(k, ())) == 1:
                (f9, a9), (f6, a6) = g69[k][0], g66[k][0]
                for ax in ("x_axis", "y_axis"):
                    if a9.get(ax) is not None and a6.get(ax) is not None:
                        ax9 = dict((f, it) for f, it in g69.get("axis", ()))
                        ax6 = dict((f, it) for f, it in g66.get("axis", ()))
                        vote(a9[ax], a6[ax], "axis(%s)" % ax[0], pc69, pc66, blk,
                             ax9.get(a9[ax]), ax6.get(a6[ax]))
                        used_axes69.add(a9[ax])
                        used_axes66.add(a6[ax])
        for k in g69:
            a = sorted(x for x in g69[k] if not (k == "axis" and x[0] in used_axes69))
            b = sorted((x for x in g66.get(k, ()) if not (k == "axis" and x[0] in used_axes66)),
                       key=lambda x: x[0])
            a.sort(key=lambda x: x[0])
            if not a:
                continue
            if len(a) != len(b):
                st["kind_count_mismatch"] += 1
                continue
            for (f9, it9), (f6, it6) in zip(a, b):
                vote(f9, f6, k, pc69, pc66, blk, it9, it6)
    return votes, st


def fault_records(buf, an):
    """Fault-path records in the program constants (see c166_analysis
    _fault_path_tables): +0 u16 id, +2..+8 four near (DPP0) pointers to the
    DTC code words, +10.. further fields.  -> {(id, tail): [(rec, [f0..f3])]}"""
    w16 = lambda o: buf[o] | (buf[o + 1] << 8)
    out = collections.defaultdict(list)
    o = 0x10002
    while o < 0x70000 - 16:
        if any((o + i) in an.w.owner for i in range(8)):
            o += 2
            continue
        p = w16(o)
        if 0x100 <= p < 0x4000 and not p & 1 and all(w16(o + 2 * k) == p + 2 * k for k in range(1, 4)):
            rec = o - 2
            key = (w16(rec), bytes(buf[o + 8:o + 16]))
            out[key].append((rec, [CAL_LO + p + 2 * k for k in range(4)]))
            o += 8
            continue
        o += 2
    return out


def pair_fault_records(b69, an69, b66, an66, votes, st):
    """Pair records with the same id and the same trailing fields (unique in
    both programs); each pair gives four DTC-word correspondences."""
    r69, r66 = fault_records(b69, an69), fault_records(b66, an66)
    for key, L9 in r69.items():
        L6 = r66.get(key)
        if len(L9) != 1 or not L6 or len(L6) != 1:
            st["fault_records_unpaired"] += 1
            continue
        (rec9, f9), (rec6, f6) = L9[0], L6[0]
        st["fault_records_paired"] += 1
        for x, y in zip(f9, f6):
            votes[x].append((y, "fault-record", rec9, rec6, 50, None))


# --------------------------------------------------------------------------
# calibration byte alignment (used only as a tie-breaker / pattern evidence)
def cal_byte_align(b69, b66):
    sm = difflib.SequenceMatcher(None, b69[CAL_LO:CAL_HI], b66[CAL_LO:CAL_HI], autojunk=False)
    return [(m.a + CAL_LO, m.b + CAL_LO, m.size) for m in sm.get_matching_blocks() if m.size >= 8]


def byte_delta(blocks, a, n):
    for a9, a6, s in blocks:
        if a9 <= a and a + n <= a9 + s:
            return a6 - a9
    return None


# --------------------------------------------------------------------------
# 4. locations and struct checks
def read(buf, a, bits, signed=False, endian="le"):
    n = bits // 8
    v = int.from_bytes(buf[a:a + n], "little" if endian == "le" else "big")
    if signed and v >= 1 << (bits - 1):
        v -= 1 << bits
    return v


class Loc:
    __slots__ = ("key", "item", "role", "a", "bits", "n", "size", "is_axis", "endian",
                 "signed", "title", "weak")

    def __init__(self, item, role, a, bits, n, is_axis, endian, signed):
        self.key = "%d:%s" % (item["_idx"], role)
        self.item = item
        self.role = role
        self.a = a
        self.bits = bits
        self.n = n
        self.size = bits // 8 * n
        self.is_axis = is_axis
        self.endian = endian
        self.signed = signed
        self.title = item.get("title")
        self.weak = None


def locations(items):
    out = []
    for it in items:
        if "address" not in it:
            continue
        bits = it.get("bits", 8)
        n = it.get("rows", 1) * it.get("cols", 1) if it["kind"] == "table" else 1
        is_axis = "Axis" in (it.get("categories") or [])
        out.append(Loc(it, "z", int(it["address"], 16), bits, n, is_axis,
                       it.get("endian", "be"), it.get("signed", False)))
        for ax, ad in (it.get("axes") or {}).items():
            if "address" in ad:
                out.append(Loc(it, ax, int(ad["address"], 16), ad.get("bits", 8),
                               ad.get("count", 1), True, ad.get("endian", "be"),
                               ad.get("signed", False)))
    return out


def values(buf, loc, a):
    e = loc.bits // 8
    return [read(buf, a + i * e, loc.bits, loc.signed, loc.endian) for i in range(loc.n)]


def count_prefix(buf, loc, a):
    e = loc.bits // 8
    if a - e < CAL_LO:
        return None
    return read(buf, a - e, loc.bits, False, loc.endian)


def struct_check(b69, b66, loc, a66):
    """-> (ok, ident, notes)."""
    notes = []
    if not (CAL_LO <= a66 and a66 + loc.size <= CAL_HI):
        return False, False, ["outside calibration"]
    ident = b69[loc.a:loc.a + loc.size] == b66[a66:a66 + loc.size]
    ok = True
    if loc.size >= 2 and all(x == 0xFF for x in b66[a66:a66 + loc.size]) and \
            not all(x == 0xFF for x in b69[loc.a:loc.a + loc.size]):
        return False, False, ["erased (FF) in 430066"]
    if loc.n > 1 or loc.is_axis:
        p9 = count_prefix(b69, loc, loc.a)
        if p9 == loc.n:
            p6 = count_prefix(b66, loc, a66)
            if p6 != loc.n:
                ok = False
                notes.append("count prefix %s != %d" % (p6, loc.n))
            else:
                notes.append("count prefix %d preserved" % loc.n)
        v9 = values(b69, loc, loc.a)
        if (loc.is_axis or p9 == loc.n) and loc.n >= 3 and all(x < y for x, y in zip(v9, v9[1:])):
            v6 = values(b66, loc, a66)
            if not all(x < y for x, y in zip(v6, v6[1:])):
                ok = False
                notes.append("axis no longer ascending")
            else:
                notes.append("ascending preserved")
    return ok, ident, notes


# --------------------------------------------------------------------------
# placement
def code_evidence(loc, votes, b69):
    e = loc.bits // 8
    lo = loc.a
    if (loc.n > 1 or loc.is_axis) and count_prefix(b69, loc, loc.a) == loc.n:
        lo = loc.a - e          # count prefix belongs to the struct
    ev = []
    for f in range(lo, loc.a + max(loc.size, 1)):
        for f66, kind, pc69, pc66, blk, shape in votes.get(f, ()):
            ev.append({"d": f66 - f, "kind": kind, "at": f - loc.a, "pc69": pc69,
                       "pc66": pc66, "blk": blk, "shape": shape})
    return ev


def informative(b69, L):
    """Bytes distinctive enough that an identical match means something."""
    seg = b69[L.a:L.a + L.size]
    return L.size >= 4 and len(set(seg)) >= 3


def place_all(locs, votes, b69, b66, bblocks):
    res = {}
    # pass 1: code-site correspondence, cross-checked with the calibration
    # byte alignment
    bsize = {}
    for L in locs:
        for a9, a6, s in bblocks:
            if a9 <= L.a and L.a + max(L.size, 1) <= a9 + s:
                bsize[L.key] = (a6 - a9, s)
                break
    pending = []
    bypat = collections.defaultdict(list)
    for L in locs:
        if informative(b69, L):
            bypat[bytes(b69[L.a:L.a + L.size])].append(L)
    for L in locs:
        ev = code_evidence(L, votes, b69)
        if not ev:
            continue
        if any(x["kind"] not in WEAK_KINDS for x in ev):
            ev = [x for x in ev if x["kind"] not in WEAK_KINDS]
        w = collections.Counter()
        for x in ev:
            w[x["d"]] += min(x["blk"], 50) * (0.25 if x["kind"] in WEAK_KINDS else 1)
        d = w.most_common(1)[0][0]
        ok, ident, notes = struct_check(b69, b66, L, L.a + d)
        strong = [x for x in ev if x["d"] == d and x["blk"] >= MIN_BLOCK_HIGH
                  and x["kind"] not in WEAK_KINDS]
        shape_bad = any(x["shape"] is False for x in ev if x["d"] == d)
        sites = sorted(set("%06X->%06X(%s,run %d)" % (x["pc69"], x["pc66"], x["kind"], x["blk"])
                           for x in ev if x["d"] == d))
        evs = "code: %d paired reference site(s), e.g. %s" % (len(sites), "; ".join(sites[:3]))
        if len(w) > 1:
            notes.append("code votes disagree %s" % {k: round(v) for k, v in w.items()})
        if not ident and informative(b69, L):
            twin = [X for X in bypat.get(bytes(b66[L.a + d:L.a + d + L.size]), ())
                    if X is not L and abs(X.a - L.a) <= 512]
            if twin:
                # the 430066 object at the paired address carries exactly
                # the bytes of another 430069 item: the pair slid along a
                # run of repetitive code (one call more or less in 430066)
                L.weak = None
                res[L.key] = {"d": d, "method": "code", "confidence": "low", "ident": False,
                              "struct_ok": ok, "code_sites": len(sites), "evidence": evs,
                              "notes": notes + ["rejected: 430066 bytes at 0x%05X equal 430069 item %s@%05X "
                                                "(pair slid in repetitive code)" % (L.a + d, twin[0].title, twin[0].a)]}
                res[L.key]["retry"] = True
                continue
        dB, bs = bsize.get(L.key, (None, 0))
        if dB is not None and dB != d and not (ident and informative(b69, L)):
            okB, _, nB = struct_check(b69, b66, L, L.a + dB)
            if okB and informative(b69, L) and bs >= 32:
                # the 430069 bytes reappear unchanged in a long aligned
                # block at another shift: the data layout is unchanged and
                # the 430066 program uses a different object at this site
                res[L.key] = {"d": dB, "method": "pattern", "confidence": "medium", "ident": True,
                              "struct_ok": True, "code_sites": 0,
                              "notes": nB + ["430066 code at the paired site uses 0x%05X instead "
                                             "(program differs here)" % (L.a + d)],
                              "evidence": "pattern: inside a %d-byte block aligned at %+d; overrides %s"
                                          % (bs, dB, evs)}
                continue
            notes.append("calibration byte alignment suggests %+d" % dB)
        if not ok or shape_bad:
            if shape_bad:
                notes.append("lookup dims differ between programs")
            res[L.key] = {"d": d, "method": "code", "confidence": "low", "ident": ident,
                          "struct_ok": ok, "notes": notes, "code_sites": len(sites), "evidence": evs}
            continue
        if all(x["kind"] in WEAK_KINDS for x in ev):
            # only register values that may not be calibration pointers at
            # all: a candidate for the neighbour passes, never a placement
            L.weak = (d, evs)
            continue
        if not strong and not (ident and informative(b69, L)):
            # short matched run and nothing else to confirm it: decide later
            pending.append((L, d, evs, notes))
            continue
        # high: a long matched run, or a short one whose target carries the
        # unchanged, distinctive 430069 bytes (two independent agreements)
        conf = "high" if (strong or (ident and informative(b69, L))) and len(w) == 1 and \
            (dB is None or dB == d) else "medium"
        res[L.key] = {"d": d, "method": "code", "confidence": conf, "ident": ident,
                      "struct_ok": ok, "notes": notes, "code_sites": len(sites), "evidence": evs}
    # weak code placements: accept when a neighbouring code placement has
    # the same shift, otherwise leave for the neighbour passes
    order_c = sorted((L for L in locs if L.key in res and res[L.key]["method"] == "code"),
                     key=lambda L: L.a)
    pos = [L.a for L in order_c]
    for L, d, evs, notes in pending:
        k = bisect.bisect_left(pos, L.a)
        near = [order_c[i] for i in (k - 1, k) if 0 <= i < len(order_c)]
        if any(res[N.key]["d"] == d for N in near):
            ok, ident, n2 = struct_check(b69, b66, L, L.a + d)
            res[L.key] = {"d": d, "method": "code", "confidence": "medium", "ident": ident,
                          "struct_ok": ok, "notes": notes + ["short matched run; neighbour has the same shift"],
                          "code_sites": 1, "evidence": evs}
        else:
            L.weak = (d, evs)
    # passes 2..: neighbour-based
    order = sorted(locs, key=lambda L: (L.a, L.key))
    lowres = {}
    for rnd in range(8):
        anchors = [L for L in order if L.key in res and res[L.key]["confidence"] in ("high", "medium")]
        apos = [L.a for L in anchors]
        changed = False
        for L in order:
            if L.key in res and not res[L.key].get("retry"):
                continue
            prev_low = res.pop(L.key, None) if L.key in res else None
            k = bisect.bisect_right(apos, L.a) - 1
            P = anchors[k] if k >= 0 else None
            # next anchor strictly after (or at the same address)
            j = bisect.bisect_left(apos, L.a)
            while j < len(anchors) and anchors[j].a < L.a:
                j += 1
            N = anchors[j] if j < len(anchors) else None
            if P is N:
                N = anchors[j + 1] if j + 1 < len(anchors) else None
            dP = res[P.key]["d"] if P else None
            dN = res[N.key]["d"] if N else None
            codeP = P is not None and res[P.key]["method"] == "code"
            codeN = N is not None and res[N.key]["method"] == "code"
            lo66 = P.a + dP if P else CAL_LO
            hi66 = N.a + dN + N.size if N else CAL_HI
            nb = "between %s@%05X(%+d) and %s@%05X(%+d)" % (
                P.title if P else "-", P.a if P else 0, dP or 0,
                N.title if N else "-", N.a if N else 0, dN or 0)
            dB = byte_delta(bblocks, L.a, max(L.size, 1))
            out = None
            if P and N and dP == dN and (dB is None or dB == dP):
                ok, ident, notes = struct_check(b69, b66, L, L.a + dP)
                # changed bytes: only once the gap/pattern anchors exist,
                # so that an insertion+deletion between two far code
                # anchors cannot hide
                if ok and (ident or rnd >= 2):
                    if not ident:
                        notes = notes + ["bytes changed in 430066"]
                    conf = "high" if (ident and codeP and codeN) else "medium"
                    if L.weak and L.weak[0] != dP:
                        notes = notes + ["short-run code pair suggested %+d (rejected)" % L.weak[0]]
                    out = {"d": dP, "method": "segment", "confidence": conf, "ident": ident,
                           "struct_ok": ok, "notes": notes,
                           "evidence": "segment: " + nb}
            if out is None and (P is None) != (N is None):
                A = P or N
                dd = dP if P else dN
                dist = (L.a - (P.a + P.size)) if P else (N.a - (L.a + L.size))
                ok, ident, notes = struct_check(b69, b66, L, L.a + dd)
                e66 = L.a + dd
                ctx = (b69[L.a - 4:L.a] == b66[e66 - 4:e66] and
                       b69[L.a + L.size:L.a + L.size + 4] == b66[e66 + L.size:e66 + L.size + 4])
                if ctx:
                    notes = notes + ["4 bytes of context on both sides unchanged"]
                if ok and (0 <= dist <= 32 or ctx):
                    out = {"d": dd, "method": "segment", "confidence": "medium", "ident": ident,
                           "struct_ok": ok, "notes": notes + ["one-sided: nearest placed item %d bytes away" % dist],
                           "evidence": "segment (edge): next to %s@%05X(%+d)" % (A.title, A.a, dd)}
            if out is None and rnd >= 1:
                cands = set(x for x in (dP, dN, dB, L.weak[0] if L.weak else None) if x is not None)
                for a9, a6, s in bblocks:
                    if a9 < L.a + 64 and a9 + s > L.a - 64:
                        cands.add(a6 - a9)
                good = []
                for d in sorted(cands):
                    a66 = L.a + d
                    if not (lo66 <= a66 and a66 + L.size <= hi66):
                        continue
                    ok, ident, notes = struct_check(b69, b66, L, a66)
                    if ok and ident:
                        good.append((d, notes))
                inf = L.size >= 2 and len(set(b69[L.a:L.a + L.size])) > 1
                if len(good) == 1 and (P or N):
                    d, notes = good[0]
                    conf = "medium" if (informative(b69, L) or d == dB) else "low"
                    if L.weak and L.weak[0] == d:
                        notes = notes + ["short-run code pair agrees"]
                    out = {"d": d, "method": "gap", "confidence": conf, "ident": True,
                           "struct_ok": True, "notes": notes,
                           "evidence": "gap: only shift whose bytes match, " + nb +
                                       (" (byte alignment agrees)" if d == dB else "")}
                elif rnd >= 3 and not good and inf and L.size >= 4:
                    # pattern: unique verbatim occurrence inside the window
                    pat = b69[L.a:L.a + L.size]
                    hits = []
                    s0 = max(lo66, CAL_LO)
                    while True:
                        h = b66.find(pat, s0, min(hi66, CAL_HI))
                        if h < 0:
                            break
                        hits.append(h)
                        s0 = h + 1
                    if len(hits) == 1 and struct_check(b69, b66, L, hits[0])[0]:
                        d = hits[0] - L.a
                        conf = "medium" if L.size >= 8 else "low"
                        out = {"d": d, "method": "pattern", "confidence": conf, "ident": True,
                               "struct_ok": True, "notes": [],
                               "evidence": "pattern: unique %d-byte match in window, %s" % (L.size, nb)}
            if out is not None and out["confidence"] == "low":
                lowres[L.key] = out
                out = None
            if out is not None:
                if prev_low:
                    out["notes"] = out["notes"] + prev_low["notes"][-1:]
                res[L.key] = out
                lowres.pop(L.key, None)
                changed = True
            elif prev_low:
                res[L.key] = prev_low
        if not changed and rnd >= 3:
            break
    for k, v in lowres.items():
        res.setdefault(k, v)
    return res


# --------------------------------------------------------------------------
# math / plausibility
class Math:
    OPS = {ast.Add: lambda a, b: a + b, ast.Sub: lambda a, b: a - b,
           ast.Mult: lambda a, b: a * b, ast.Div: lambda a, b: a / b}

    def __init__(self, eq):
        self.ok = False
        try:
            self.tree = ast.parse((eq or "X").replace("x", "X"), mode="eval").body
            self.ev(self.tree, 1.0)
            self.ok = True
        except Exception:
            pass

    def ev(self, n, X):
        if isinstance(n, ast.BinOp) and type(n.op) in self.OPS:
            return self.OPS[type(n.op)](self.ev(n.left, X), self.ev(n.right, X))
        if isinstance(n, ast.UnaryOp) and isinstance(n.op, ast.USub):
            return -self.ev(n.operand, X)
        if isinstance(n, ast.Constant) and isinstance(n.value, (int, float)):
            return float(n.value)
        if isinstance(n, ast.Name) and n.id == "X":
            return X
        raise ValueError("unsupported")

    def __call__(self, x):
        try:
            return self.ev(self.tree, float(x))
        except ZeroDivisionError:
            return None


def plausibility(b69, b66, L, a66):
    m = Math(L.item.get("math") if L.role == "z" else None)
    v9, v6 = values(b69, L, L.a), values(b66, L, a66)
    if m.ok:
        v9 = [m(x) for x in v9]
        v6 = [m(x) for x in v6]
    v9 = [x for x in v9 if x is not None]
    v6 = [x for x in v6 if x is not None]
    if not v9 or not v6:
        return {"flag": False}
    lo, hi = min(v9), max(v9)
    span = max(hi - lo, abs(hi) * 0.5, abs(lo) * 0.5, 1e-9)
    xmin, xmax = L.item.get("min"), L.item.get("max")
    out_rng = 0
    if L.role == "z" and xmin is not None and xmax is not None and xmin < xmax:
        out_rng = sum(1 for x in v6 if x < xmin - 1e-6 or x > xmax + 1e-6) - \
            sum(1 for x in v9 if x < xmin - 1e-6 or x > xmax + 1e-6)
    far = [x for x in v6 if x < lo - span or x > hi + span]
    return {"flag": bool(far) or out_rng > 0, "min69": lo, "max69": hi,
            "min66": min(v6), "max66": max(v6), "outside_xdf_range_new": max(out_rng, 0)}


# --------------------------------------------------------------------------
# XDF rewriting
ITEM_RE = re.compile(r'([ \t]*)<(XDFTABLE|XDFCONSTANT)\b[^>]*\buniqueid="([^"]+)"[^>]*>.*?</\2>(\r?\n)?', re.S)
AXIS_RE = re.compile(r'<XDFAXIS\b[^>]*\bid="([xyz])".*?</XDFAXIS>', re.S)
ADDR_RE = re.compile(r'mmedaddress="([^"]+)"')


def rewrite_xdf(text, new_addr, keep, header):
    """new_addr: {(index, role): file_offset}, index = position of the
    XDFTABLE/XDFCONSTANT in the document (uniqueids are not unique in the
    430069 XDF).  Items whose index is not in `keep` are removed."""
    counter = [-1]
    def fix_addr(seg, fo):
        return ADDR_RE.sub(lambda m: 'mmedaddress="0x%X"' % (fo - XDF_BASE), seg, count=1)

    def item(m):
        counter[0] += 1
        iid = counter[0]
        if iid not in keep:
            return ""
        s = m.group(0)
        if m.group(2) == "XDFCONSTANT":
            return fix_addr(s, new_addr[(iid, "z")])

        def ax(mm):
            k = (iid, mm.group(1))
            if k in new_addr and ADDR_RE.search(mm.group(0)):
                return fix_addr(mm.group(0), new_addr[k])
            return mm.group(0)
        return AXIS_RE.sub(ax, s)
    out = ITEM_RE.sub(item, text)
    for tag, val in header.items():
        out = re.sub(r"<%s>.*?</%s>" % (tag, tag), lambda m: "<%s>%s</%s>" % (tag, val, tag),
                     out, count=1, flags=re.S)
    return out


def to_64k(text):
    t = text.replace('<BASEOFFSET offset="0x70000" subtract="0" />', '<BASEOFFSET offset="0" subtract="0" />', 1)
    t = re.sub(r'(<REGION [^>]*size=")0x80000(")', r"\g<1>0x10000\2", t, count=1)
    return t


def xml_escape(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


# --------------------------------------------------------------------------
def _overlaps(ivs):
    out = []
    s = sorted(ivs)
    for i in range(len(s)):
        for j in range(i + 1, len(s)):
            if s[j][0] >= s[i][1]:
                break
            out.append((s[i][2], s[j][2]))
    return out


def resolve_overlaps(locs, res):
    """Two items that do not overlap in 430069 must not overlap in 430066.
    The weaker placement loses (confidence, then method, then whether its
    bytes are unchanged); on a tie both are dropped."""
    byk = {L.key: L for L in locs}
    ok69 = set(frozenset(p) for p in _overlaps([(L.a, L.a + max(L.size, 1), L.key) for L in locs]))
    dropped = []
    while True:
        live = [L for L in locs if L.key in res and res[L.key]["confidence"] != "low"]
        bad = [p for p in _overlaps([(L.a + res[L.key]["d"], L.a + res[L.key]["d"] + max(L.size, 1), L.key)
                                     for L in live]) if frozenset(p) not in ok69]
        if not bad:
            return dropped
        a, b = bad[0]

        def rank(k):
            r = res[k]
            return (["high", "medium"].index(r["confidence"]), METHOD_RANK[r["method"]],
                    0 if r["ident"] else 1)
        ra, rb = rank(a), rank(b)
        losers = [a, b] if ra == rb else [b] if ra < rb else [a]
        for k in losers:
            other = b if k == a else a
            res[k]["confidence"] = "low"
            res[k]["notes"] = res[k]["notes"] + ["would overlap %s at 0x%05X in 430066" % (
                byk[other].title, byk[other].a + res[other]["d"])]
            dropped.append(k)


def build(a):
    ca.load_c166dis(a.c166dis)
    log("analysing 430069 ...")
    b69, an69, r69 = analyse(a.bin69)
    log("analysing target ...")
    b66, an66, r66 = analyse(a.bin66)
    lib_ok = ca.check_lookup_lib(b66)[0] and ca.check_lookup_lib(b69)[0]
    log("aligning code ...")
    pcmap, astats = align_code(an69, an66)
    votes, pstats = pair_refs(r69, r66, pcmap)
    pair_fault_records(b69, an69, b66, an66, votes, pstats)
    log("aligning calibration bytes ...")
    bblocks = cal_byte_align(b69, b66)
    xdf = parse_xdf.parse(a.xdf)
    items = xdf["items"]
    for i, it in enumerate(items):
        it["_idx"] = i
    byid = {it["_idx"]: it for it in items}
    id2idx = {}
    for it in items:
        id2idx.setdefault(it["id"], it["_idx"])
    locs = locations(items)
    res = place_all(locs, votes, b69, b66, bblocks)
    dropped = resolve_overlaps(locs, res)
    log("overlap resolution dropped %d placements" % len(dropped))
    # note code placements whose shift differs from both placed neighbours
    live = sorted((L for L in locs if L.key in res and res[L.key]["confidence"] != "low"),
                  key=lambda L: (L.a, L.key))
    for i, L in enumerate(live):
        r = res[L.key]
        nb = [res[x.key]["d"] for x in live[max(0, i - 1):i] + live[i + 1:i + 2]]
        if nb and all(x != r["d"] for x in nb):
            r["notes"] = r["notes"] + ["isolated shift %+d (neighbours %s)" % (r["d"], nb)]

    # item-level decision
    locs_of = collections.defaultdict(list)
    for L in locs:
        locs_of[L.item["_idx"]].append(L)
    placed, unplaced = {}, {}
    for iid, Ls in locs_of.items():
        bad = [L for L in Ls if L.key not in res or res[L.key]["confidence"] == "low"]
        if bad:
            why = []
            for L in bad:
                r = res.get(L.key)
                # what the 430069 program does with this item
                sites = set()
                for f in range(L.a - (L.bits // 8 if L.is_axis else 0), L.a + max(L.size, 1)):
                    for kind in ("scalar", "axis", "curve", "map", "indexed", "pointer-arg"):
                        it = r69.items.get((f, kind))
                        if it:
                            sites |= set(it["code"])
                kept = [pc for pc in sites if pc in pcmap]
                ctx = ("430069 code reads it at %d site(s), %d of them have a 430066 counterpart"
                       % (len(sites), len(kept))) if sites else "not read by 430069 code"
                bytes_found = b66.find(b69[L.a:L.a + L.size], CAL_LO, CAL_HI) >= 0 if L.size >= 4 else None
                if bytes_found is False:
                    ctx += "; its bytes do not occur in the 430066 calibration"
                if r is None:
                    msg = ("no code pair and no unique shift fits between the neighbours "
                           "(no candidate reproduces the bytes); %s" % ctx)
                else:
                    msg = "low confidence (%s; %s); %s" % (r["evidence"], "; ".join(r["notes"]), ctx)
                why.append("%s: %s" % (L.role, msg))
            unplaced[iid] = "; ".join(why)
        else:
            placed[iid] = Ls
    # linked axes: a table whose axis item is unplaced is dropped too
    changed = True
    while changed:
        changed = False
        for iid in list(placed):
            for ax, ad in (byid[iid].get("axes") or {}).items():
                lk = id2idx.get(ad.get("link"))
                if lk is not None and lk not in placed:
                    unplaced[iid] = "linked %s axis %s (%s) not placed" % (ax, lk, ad.get("link_title"))
                    del placed[iid]
                    changed = True
                    break

    # validation
    val = collections.Counter({k: 0 for k in (
        "new_overlaps_in_430066", "count_prefix_checked", "count_prefix_fail",
        "linked_axis_checked", "linked_axis_count_fail", "plausibility_flags",
        "referenced_by_430066_code", "referenced_by_430066_weak_only",
        "not_referenced_by_430066_code", "bytes_identical", "locations_placed")})
    issues = collections.defaultdict(list)
    iv69, iv66 = [], []
    for iid, Ls in placed.items():
        for L in Ls:
            r = res[L.key]
            a66 = L.a + r["d"]
            iv69.append((L.a, L.a + L.size, L.key))
            iv66.append((a66, a66 + L.size, L.key))
    ov69 = set()
    s = sorted(iv69)
    for i in range(len(s)):
        for j in range(i + 1, len(s)):
            if s[j][0] >= s[i][1]:
                break
            ov69.add(frozenset((s[i][2], s[j][2])))
    s = sorted(iv66)
    new_ov = []
    for i in range(len(s)):
        for j in range(i + 1, len(s)):
            if s[j][0] >= s[i][1]:
                break
            if frozenset((s[i][2], s[j][2])) not in ov69:
                new_ov.append((s[i][2], s[j][2]))
    val["overlaps_in_430069_xdf"] = len(ov69)
    val["new_overlaps_in_430066"] = len(new_ov)
    issues["new_overlaps"] = new_ov
    # count prefix vs dims for tables via linked axes
    for iid, Ls in placed.items():
        it = byid[iid]
        for L in Ls:
            p9 = count_prefix(b69, L, L.a)
            if (L.n > 1 or L.is_axis) and p9 == L.n:
                val["count_prefix_checked"] += 1
                if count_prefix(b66, L, L.a + res[L.key]["d"]) != L.n:
                    val["count_prefix_fail"] += 1
        if it["kind"] == "table":
            for ax, ad in (it.get("axes") or {}).items():
                lk = id2idx.get(ad.get("link"))
                if lk is not None and lk in placed:
                    AL = [x for x in placed[lk] if x.role == "z"][0]
                    p6 = count_prefix(b66, AL, AL.a + res[AL.key]["d"])
                    val["linked_axis_checked"] += 1
                    if p6 != ad.get("count"):
                        # the axis count in the 430066 data disagrees with the table dims
                        if count_prefix(b69, AL, AL.a) == ad.get("count"):
                            val["linked_axis_count_fail"] += 1
                            issues["linked_axis_count_fail"].append(iid)
    # is the 430066 location read by the 430066 program?
    refpos66 = collections.defaultdict(set)
    for (f, kind), it in r66.items.items():
        refpos66[f].add(kind)
    referenced = {}
    for iid, Ls in placed.items():
        for L in Ls:
            a66 = L.a + res[L.key]["d"]
            e = L.bits // 8
            ks = set()
            for f in range(a66 - e, a66 + max(L.size, 1)):
                ks |= refpos66.get(f, set())
            referenced[L.key] = sorted(ks)
            if ks - {"data-pointer", "pointer-arg", "indexed"}:
                val["referenced_by_430066_code"] += 1
            elif ks:
                val["referenced_by_430066_weak_only"] += 1
            else:
                val["not_referenced_by_430066_code"] += 1
    plaus = {}
    for iid, Ls in placed.items():
        for L in Ls:
            p = plausibility(b69, b66, L, L.a + res[L.key]["d"])
            if p.get("flag"):
                plaus[L.key] = p
            if res[L.key]["ident"]:
                val["bytes_identical"] += 1
            val["locations_placed"] += 1
    val["plausibility_flags"] = len(plaus)

    # stats
    conf = collections.Counter()
    meth = collections.Counter()
    for iid, Ls in placed.items():
        c = min((res[L.key]["confidence"] for L in Ls), key=["high", "medium", "low"].index)
        conf[c] += 1
        for L in Ls:
            meth[res[L.key]["method"]] += 1
    shifts = collections.Counter(res[L.key]["d"] for Ls in placed.values() for L in Ls)

    def item_rec(iid):
        it = byid[iid]
        rec = {"index": iid, "id": it["id"], "title": it.get("title"), "kind": it["kind"],
               "categories": it.get("categories")}
        if iid in placed:
            locs_r = []
            for L in placed[iid]:
                r = res[L.key]
                lr = {"role": L.role, "addr_430069": "0x%05X" % L.a,
                      "addr_430066": "0x%05X" % (L.a + r["d"]), "shift": r["d"],
                      "method": r["method"], "confidence": r["confidence"],
                      "bytes_identical": r["ident"], "evidence": r["evidence"]}
                if r["notes"]:
                    lr["checks"] = r["notes"]
                lr["refs_430066"] = referenced[L.key]
                if L.key in plaus:
                    lr["plausibility_flag"] = plaus[L.key]
                locs_r.append(lr)
            rec["confidence"] = min((x["confidence"] for x in locs_r),
                                    key=["high", "medium", "low"].index)
            rec["locations"] = locs_r
        else:
            rec["addr_430069"] = it.get("address")
            rec["reason"] = unplaced[iid]
        return rec

    doc = {
        "description": "Per-item mapping of the MS4x 430069 XDF onto SW 430066 "
                       "(the %s). Addresses are file offsets in the 512 KB image; "
                       "XDF mmedaddress = offset - 0x70000." % a.label,
        "generator": "tools/rebase_xdf.py",
        "source_xdf": os.path.basename(a.xdf),
        "reference_binary": os.path.basename(a.bin69),
        "target_binary": a.label,
        "lookup_library_identical": lib_ok,
        "code_alignment": astats,
        "reference_pairing": dict(pstats),
        "calibration_byte_alignment_blocks": len(bblocks),
        "counts": {"items": len(items), "placed": len(placed), "unplaced": len(unplaced),
                   "placed_by_confidence": dict(conf),
                   "locations_by_method": dict(meth),
                   "shifts": {str(k): v for k, v in sorted(shifts.items())}},
        "validation": dict(val),
        "validation_issues": {k: v for k, v in issues.items() if v},
        "confidence_rules": {
            "high": "code: paired reference in a matched run of >= %d instructions, one delta, struct check passed; "
                    "or segment: between two code-placed neighbours with the same shift and bytes identical" % MIN_BLOCK_HIGH,
            "medium": "code with a short run/weak (indexed) reference or conflicting votes resolved by struct check; "
                      "segment with changed bytes; gap: the only candidate shift whose bytes match; "
                      "pattern: unique >= 8-byte match in the neighbour window",
            "low": "left out of the XDF"},
        "items": [item_rec(iid) for iid in sorted(placed)],
        "unplaced": [item_rec(iid) for iid in sorted(unplaced, key=lambda i: int(byid[i]["address"], 16))],
    }
    os.makedirs(os.path.dirname(os.path.abspath(a.map)), exist_ok=True)
    with open(a.map, "w") as fh:
        json.dump(doc, fh, indent=1)
        fh.write("\n")

    # XDF
    text = open(a.xdf, "rb").read().decode("latin-1")
    new_addr = {}
    for iid, Ls in placed.items():
        for L in Ls:
            new_addr[(iid, L.role)] = L.a + res[L.key]["d"]
    desc = ("XDF for Siemens MS43 firmware 430066, rebased from MS4x 430069 XDF by ms43-wiki, "
            "addresses evidence-mapped (tools/rebase_xdf.py, data/xdf_430066_map.json). "
            "%d of %d items placed; %d left out. Not verified on a car: check values before flashing.\n\n"
            "Original: XDF for Siemens MS43 firmware 430069 by the MS4x Dev Team.\n\n"
            "Warning! This file is autogenerated and could contain errors so use at your own risk"
            % (len(placed), len(items), len(unplaced)))
    header = {"deftitle": "MS430066 (rebased from MS430069)",
              "description": xml_escape(desc),
              "author": "MS4x Dev Team (430069 XDF); 430066 rebase by ms43-wiki"}
    if "\r\n" in text:
        header = {k: v.replace("\n", "\r\n") for k, v in header.items()}
    out = rewrite_xdf(text, new_addr, set(placed), header)
    out = out.replace("!!!Use only with MS430069!!!", "!!!Use only with MS430066 (rebased XDF)!!!")
    for path, t in ((a.out512, out), (a.out64, to_64k(out))):
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        with open(path, "wb") as fh:
            fh.write(t.encode("latin-1"))
    if a.scratch:
        os.makedirs(a.scratch, exist_ok=True)
        with open(os.path.join(a.scratch, "pairs.json"), "w") as fh:
            json.dump({"%05X" % f: sorted(set("%05X:%s" % (v[0], v[1]) for v in vs))
                       for f, vs in sorted(votes.items())}, fh, indent=0)
        with open(os.path.join(a.scratch, "cal_byte_blocks.json"), "w") as fh:
            json.dump([["0x%05X" % x, "0x%05X" % y, s] for x, y, s in bblocks], fh)
    log(json.dumps(doc["counts"], indent=1))
    log(json.dumps(doc["validation"], indent=1))
    return doc


# --------------------------------------------------------------------------
def check(a):
    """Round trip: parse both XDFs, decode every item from the target image,
    compare with the map, with each other and (optionally) with the source
    XDF (only addresses may differ)."""
    b66 = open(a.bin66, "rb").read()
    cal = b66[CAL_LO:CAL_HI]
    m = json.load(open(a.map))
    x512 = parse_xdf.parse(a.out512)
    x64 = parse_xdf.parse(a.out64)
    errs = []
    if x512["header"]["base_offset"] != "0x70000":
        errs.append("512K base offset %s" % x512["header"]["base_offset"])
    if x64["header"]["base_offset"] != "0x00000":
        errs.append("64K base offset %s" % x64["header"]["base_offset"])
    recs = m["items"]
    if len(recs) != len(x512["items"]) or len(recs) != len(x64["items"]):
        errs.append("item counts: map %d, 512K %d, 64K %d" % (len(recs), len(x512["items"]), len(x64["items"])))
    src = parse_xdf.parse(a.xdf)["items"] if a.xdf else None
    keys = ("title", "kind", "bits", "rows", "cols", "math", "categories", "signed",
            "endian", "min", "max", "units")
    dec = collections.Counter()
    ids512 = set(it["id"] for it in x512["items"])
    for rec, it, o in zip(recs, x512["items"], x64["items"]):
        if rec["id"] != it["id"] or it["id"] != o["id"]:
            errs.append("order mismatch at %s" % rec["index"])
            continue
        want = {L["role"]: int(L["addr_430066"], 16) for L in rec["locations"]}
        got = {"z": (it, o)}
        for k, v in (it.get("axes") or {}).items():
            if "address" in v:
                got[k] = (v, o["axes"][k])
        if set(got) != set(want):
            errs.append("roles differ %s" % rec["index"])
            continue
        for role, (d5, d4) in got.items():
            a5, a4 = int(d5["address"], 16), int(d4["address"], 16)
            if a5 != want[role]:
                errs.append("address differs from map %s:%s" % (rec["index"], role))
            if a5 - CAL_LO != a4:
                errs.append("512K/64K address mismatch %s:%s" % (rec["index"], role))
            bits = d5.get("bits", 8)
            n = (it.get("rows", 1) * it.get("cols", 1) if it["kind"] == "table" else 1) \
                if role == "z" else d5.get("count", 1)
            e = bits // 8
            if not (CAL_LO <= a5 and a5 + n * e <= CAL_HI):
                errs.append("out of range %s:%s" % (rec["index"], role))
                continue
            order = "little" if d5.get("endian") == "le" else "big"
            v512 = [int.from_bytes(b66[a5 + i * e:a5 + (i + 1) * e], order) for i in range(n)]
            v64 = [int.from_bytes(cal[a4 + i * e:a4 + (i + 1) * e], order) for i in range(n)]
            if v512 != v64:
                errs.append("decode differs %s:%s" % (rec["index"], role))
            mt = Math(it.get("math") if role == "z" else None)
            if mt.ok:
                [mt(v) for v in v512]
            dec[it["kind"] if role == "z" else "embedded axis"] += 1
        for ax, ad in (it.get("axes") or {}).items():
            if ad.get("link") and ad["link"] not in ids512:
                errs.append("dangling axis link %s -> %s" % (it["id"], ad["link"]))
        if src is not None:
            s = src[rec["index"]]
            for k in keys:
                if s.get(k) != it.get(k):
                    errs.append("field %s changed for %s" % (k, rec["index"]))
            if s.get("description") != it.get("description") and \
                    "MS430069" not in (s.get("description") or ""):
                errs.append("description changed for %s" % rec["index"])
            for k in ("x", "y"):
                sa, ta = (s.get("axes") or {}).get(k, {}), (it.get("axes") or {}).get(k, {})
                if {q: v for q, v in sa.items() if q not in ("address", "xdf_address")} != \
                        {q: v for q, v in ta.items() if q not in ("address", "xdf_address")}:
                    errs.append("axis %s changed for %s" % (k, rec["index"]))
    out = {"items_512K": len(x512["items"]), "items_64K": len(x64["items"]),
           "locations_decoded": dict(dec), "errors": len(errs), "first_errors": errs[:20]}
    print(json.dumps(out, indent=1))
    return not errs


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd", required=True)
    b = sp.add_parser("build")
    b.add_argument("--bin69", required=True)
    b.add_argument("--bin66", required=True)
    b.add_argument("--xdf", required=True, help="430069 512K XDF (BASEOFFSET 0x70000)")
    b.add_argument("--c166dis")
    b.add_argument("--label", default="private 430066 read")
    b.add_argument("--map", required=True)
    b.add_argument("--out512", required=True)
    b.add_argument("--out64", required=True)
    b.add_argument("--scratch")
    c = sp.add_parser("check")
    c.add_argument("--bin66", required=True)
    c.add_argument("--map", required=True)
    c.add_argument("--out512", required=True)
    c.add_argument("--out64", required=True)
    c.add_argument("--xdf")
    a = ap.parse_args()
    if a.cmd == "build":
        build(a)
    else:
        sys.exit(0 if check(a) else 1)


if __name__ == "__main__":
    main()
