#!/usr/bin/env python3
"""MS43 (Siemens, C167CR) code analysis: CFG, data references, lookups.

Uses the independent C166 disassembler package `c166dis` (to be published
separately).  Location: --c166dis DIR, env C166DIS, default ../c166dis
relative to this repository.  Run with `python3 -I`.

  python3 -I tools/c166_analysis.py BIN [--out data/code_refs.json]
        [--listing research/.../listing.txt] [--c166dis DIR]

Memory model (ECU bus -> file offset, see nfsx raw-ds2-flashing.md §5.3):
  0x000000-0x00BFFF -> file 0x00000 (boot sector, segment 0)
  0x090000-0x0EFFFF -> file 0x10000 (program, segments 9..14)
  0x070000-0x07FFFF -> file 0x70000 (calibration, 1:1)
  0x050000-0x05FFFF -> file 0x70000 (RAM copy of calibration made at init by
                       0x0E2FAE when the 'cal in RAM' flag is clear; pages
                       0x14..0x17 mirror pages 0x1C..0x1F)
App DPPs (set at 0x0E3040 and 0x0D009E..): DPP0=0x1C (cal 0x70000), DPP1=0x3B
(program constants 0x0EC000), DPP2=0x10 (ext. RAM 0x40000), DPP3=0x03 (SFR).
"""

import argparse
import json
import os
import sys
from collections import defaultdict, Counter

HERE = os.path.dirname(os.path.abspath(__file__))


def load_c166dis(path=None):
    p = path or os.environ.get("C166DIS") or os.path.join(HERE, "..", "..", "c166dis")
    p = os.path.abspath(p)
    if p not in sys.path:
        sys.path.insert(0, p)
    import c166dis  # noqa: F401
    return p


# ---------------------------------------------------------------------------
WINDOWS = [(0x000000, 0x00BFFF, 0x00000),
           (0x070000, 0x07FFFF, 0x70000),
           (0x090000, 0x0EFFFF, 0x10000)]
CAL_RAM = (0x050000, 0x05FFFF)       # RAM mirror of the calibration
DPP_APP = (0x1C, 0x3B, 0x10, 0x03)
CAL_LO, CAL_HI = 0x70000, 0x80000     # file offsets of the calibration


def phys_to_file(p):
    """ECU physical address -> file offset (None if not flash/cal-mirror)."""
    if p is None:
        return None
    if 0x070000 <= p <= 0x07FFFF:
        return p
    if CAL_RAM[0] <= p <= CAL_RAM[1]:
        return p - 0x050000 + 0x70000
    if 0x090000 <= p <= 0x0EFFFF:
        return p - 0x80000
    if 0x000000 <= p <= 0x00BFFF:
        return p
    return None


class Analysis:
    def __init__(self, buf, log=print):
        from c166dis import Image, Walker
        from c166dis.track import AddrModel
        self.buf = buf
        self.img = Image(buf, WINDOWS)
        self.model = AddrModel(DPP_APP)
        self.log = log
        self.stats = {}

    # -- memory helpers -----------------------------------------------------
    def reader(self, p, n):
        o = phys_to_file(p)
        if o is None or o < 0x10000 and o >= 0xC000:
            return None
        if o + n > len(self.buf):
            return None
        return self.buf[o] if n == 1 else self.buf[o] | (self.buf[o + 1] << 8)

    def code_ok(self, a):
        o = self.img.off(a)
        return o is not None and (o < 0xC000 or 0x10000 <= o < 0x70000)

    def plausible(self, t):
        if t & 1 or not self.code_ok(t):
            return False
        try:
            self.img.decode(t)
            return True
        except Exception:
            return False

    # -- CFG ------------------------------------------------------------------
    def walk(self):
        from c166dis import Walker
        from c166dis.jumptab import make_hook
        img = self.img
        entries = list(range(0, 0x200, 4))
        # program header at file 0x6ED00: far pointers; +0x06 = app entry
        app_entry = img.u16(0x0EED06) | (img.u16(0x0EED08) << 16)
        entries.append(app_entry)
        self.app_entry = app_entry
        known = set()
        while True:
            w = Walker(img, self.code_ok)
            w.tables = {}
            w.extra_hooks.append(make_hook(self.model, self.reader,
                                           self.plausible, known_tables=known))
            w.run(entries)
            nk = set(t for t, n in w.tables.values())
            if nk <= known:
                break
            known |= nk
        self.w = w
        self._stat("vectors+entry", )
        # stage 2: code following a terminator (RET/RETS/JMPS/...) at gap starts
        self._gap_rounds("gap-starts")
        # stage 3: tables of >=2 consecutive far code pointers (lo16, seg16)
        self.ptr_entries = []
        cands = self._far_ptrs()
        runs = self._runs(cands)
        ok = 0
        for run in runs:
            if len(run) < 2:
                continue
            for t, o in run:
                if self.plausible(t) and w.try_entry(t, accept=self._accept):
                    w.funcs.add(t)
                    self.ptr_entries.append((t, o, "table"))
                    ok += 1
        self.log("far-pointer tables: %d pointers accepted" % ok)
        self._gap_rounds("ptr-tables")
        # stage 4: isolated far pointers still lying in undecoded bytes,
        # target must start a gap (i.e. sits on a code boundary)
        gs = set(self.img.log(g) for g in self._gap_starts(any_prev=True))
        ok = 0
        for t, o in self._far_ptrs():
            if t in gs and t not in w.insns and self.plausible(t) and \
                    w.try_entry(t, accept=self._accept):
                w.funcs.add(t)
                self.ptr_entries.append((t, o, "isolated"))
                ok += 1
        self.log("isolated far pointers accepted %d" % ok)
        self._gap_rounds("isolated-ptrs")
        return w

    def _far_ptrs(self):
        w = self.w
        out = []
        for o in range(0x10000, 0x70000 - 3, 2):
            if any((o + i) in w.owner for i in range(4)):
                continue
            lo = self.buf[o] | (self.buf[o + 1] << 8)
            hi = self.buf[o + 2] | (self.buf[o + 3] << 8)
            if 0x09 <= hi <= 0x0E and not lo & 1:
                out.append(((hi << 16) | lo, o))
        return out

    @staticmethod
    def _runs(cands):
        runs, cur = [], []
        for t, o in cands:
            if cur and o == cur[-1][1] + 4:
                cur.append((t, o))
            else:
                if cur:
                    runs.append(cur)
                cur = [(t, o)]
        if cur:
            runs.append(cur)
        return runs

    def _gap_rounds(self, name):
        w = self.w
        for rnd in range(20):
            added = 0
            for g in self._gap_starts():
                t = self.img.log(g)
                if t is not None and w.try_entry(t, accept=self._accept):
                    w.funcs.add(t)
                    added += 1
            if not added:
                break
        self._stat(name)

    def _accept(self, sub):
        # reject speculative walks that run into erased flash or data-like
        # code (runs of ADD R0,R0 = 0x0000)
        zeros = sum(1 for i in sub.insns.values() if i.raw == b"\x00\x00")
        return zeros <= 2

    def _gap_starts(self, any_prev=False):
        """File offsets where undecoded bytes start right after a flow
        terminator (optionally after 0xFF filler)."""
        w = self.w
        starts = []
        o = 0x10000
        end = 0x70000
        while o < end:
            if o in w.owner:
                o += 1
                continue
            s = o
            while o < end and o not in w.owner:
                o += 1
            s2 = s
            while s2 < o and self.buf[s2] == 0xFF:
                s2 += 1
            if s2 & 1:
                s2 += 1
            if o - s2 < 4:
                continue
            prev = w.insns.get(w.owner.get(s - 1, -1))
            if any_prev or (prev is not None and prev.flow in
                            ("ret", "jmp", "ijmp", "stop")):
                starts.append(s2)
        return starts

    def _stat(self, name):
        cov = self.w.coverage(0x10000, 0x70000)
        nonff = sum(1 for o in range(0x10000, 0x70000) if self.buf[o] != 0xFF)
        boot = self.w.coverage(0, 0xC000)
        self.stats[name] = {"insns": len(self.w.insns), "funcs": len(self.w.funcs),
                            "program_bytes_decoded": cov,
                            "program_pct_of_384k": round(100.0 * cov / 0x60000, 1),
                            "program_pct_of_non_ff": round(100.0 * cov / nonff, 1),
                            "boot_bytes_decoded": boot,
                            "invalid": len(self.w.invalid)}
        self.log(name, self.stats[name])


# ---------------------------------------------------------------------------
# Lookup-routine catalogue (430069; verified by reading each routine, see
# docs/layout/code.md).  Direct routines take a far pointer R12=offset,
# R13=page (DPP0 is loaded with R13, or EXTP R13 is used); the descriptor
# routines take R12 = near (DPP) pointer to a descriptor
#   +0 table off, +2 table page, +4 X-axis off, +6 X-axis page,
#   +8 Y-axis off, +A Y-axis page                 (1D: first 8 bytes)
# Axis layout: count N (u8 or u16) followed by N ascending values.
# 2D tables are X-major: element (ix, iy) at ix*Ny + iy.
LOOKUPS_430069 = {
    # direct axis search: (kind, axis-id, elem, interpolating)
    0x0D0060: ("axis", "X", 1, True), 0x0D0002: ("axis", "Y", 1, True),
    0x0D0114: ("axis", "X", 2, True), 0x0D00B6: ("axis", "Y", 2, True),
    0x0D0462: ("axis", "X", 1, False), 0x0D03EE: ("axis", "Y", 1, False),
    0x0D039A: ("axis", "X", 2, False), 0x0D0358: ("axis", "Y", 2, False),
    # direct table read using the last axis search results (0xFB6B..0xFB6D,
    # 0xE390/0xE392): (kind, dims, elem, interpolating)
    0x0D022A: ("table", 1, 2, True), 0x0D0262: ("table", 1, 1, True),
    0x0D0168: ("table", 2, 2, True), 0x0D029A: ("table", 2, 1, True),
    0x0D0454: ("table", 1, 2, False), 0x0D042E: ("table", 1, 1, False),
    0x0D03D2: ("table", 2, 2, False), 0x0D043A: ("table", 2, 1, False),
    # descriptor routines: (kind, dims, x elem, y elem, table elem, interp)
    0x0D049A: ("desc", 2, 2, 2, 2, True), 0x0D05B2: ("desc", 2, 1, 1, 1, True),
    0x0D06D6: ("desc", 1, 1, 0, 1, True), 0x0D0760: ("desc", 2, 1, 2, 1, True),
    0x0D0888: ("desc", 2, 1, 2, 2, True), 0x0D09A6: ("desc", 2, 2, 1, 2, True),
    0x0D0AC8: ("desc", 1, 2, 0, 2, True), 0x0D0B4A: ("desc", 2, 1, 1, 2, True),
    0x0D0C72: ("desc", 2, 2, 1, 1, True), 0x0D0D96: ("desc", 1, 1, 0, 2, True),
    0x0D0E22: ("desc", 1, 2, 0, 1, True), 0x0D0EAC: ("desc", 2, 2, 2, 1, True),
    0x0D0FD4: ("desc", 1, 2, 0, 1, False), 0x0D100A: ("desc", 1, 1, 0, 2, False),
    0x0D1044: ("desc", 1, 1, 0, 1, False), 0x0D107C: ("desc", 2, 1, 1, 2, False),
}
CAL_PAGES = set(range(0x1C, 0x20)) | set(range(0x14, 0x18))


def far(off, page):
    """(offset, page) far pointer -> physical address."""
    return ((page & 0x3FF) << 14) | (off & 0x3FFF)


class Refs:
    def __init__(self):
        self.items = {}       # (file_off, kind) -> dict
        self.unresolved = []  # call sites whose pointer args were unknown

    def add(self, f, kind, code_pc, **kw):
        key = (f, kind)
        it = self.items.get(key)
        if it is None:
            it = {"file": f, "kind": kind, "code": set(), "routines": set(),
                  "evidence": set()}
            self.items[key] = it
        it["code"].add(code_pc)
        for k, v in kw.items():
            if k == "routine":
                it["routines"].add(v)
            elif k == "evidence":
                it["evidence"].add(v)
            elif k == "access":
                it.setdefault("access", set()).add(v)
            else:
                old = it.get(k)
                if old is not None and old != v:
                    it.setdefault("conflicts", set()).add("%s:%s/%s" % (k, old, v))
                    # keep the larger extent
                    if k in ("size", "n") and isinstance(v, int) and v > old:
                        it[k] = v
                else:
                    it[k] = v
        return it


LOOKUP_LIB_SHA256_16 = "99cf238a11a0f736"   # file 0x50000-0x510FF (430069 == 430066)


def check_lookup_lib(buf):
    import hashlib
    h = hashlib.sha256(buf[0x50000:0x51100]).hexdigest()[:16]
    return h == LOOKUP_LIB_SHA256_16, h


def extract(an, lookups=LOOKUPS_430069):
    """Dataflow over basic blocks; collect calibration references."""
    ok, h = check_lookup_lib(an.buf)
    if not ok:
        an.log("WARNING: lookup library bytes differ (%s); routine catalogue may not apply" % h)
    from c166dis.track import Tracker, mem_operands
    w = an.w
    buf = an.buf
    refs = Refs()
    blocks = dict(w.blocks())
    starts = sorted(blocks)
    # predecessor exits
    succ_ok = {}
    end_of = {}
    for s in starts:
        last = blocks[s][-1]
        end_of[s] = last
    block_of_pc = {}
    for s in starts:
        for i in blocks[s]:
            block_of_pc[i.pc] = s
    preds = defaultdict(set)
    for s in starts:
        last = blocks[s][-1]
        nxt = last.pc + last.size
        if last.flow in ("seq", "cjmp", "call", "icall") and nxt in blocks:
            preds[nxt].add(s)
        if last.flow in ("jmp", "cjmp"):
            for t in last.targets:
                if t in blocks:
                    preds[t].add(s)
    exit_state = {}
    def u8(f):
        return buf[f]
    def u16(f):
        return buf[f] | (buf[f + 1] << 8)

    last_axis = {}   # function-local approximation: keyed by block chain
    for s in starts:
        tr = Tracker(an.model, an.reader)
        ps = preds.get(s, ())
        if ps and all(p in exit_state for p in ps) and s not in w.funcs:
            sts = [exit_state[p] for p in ps]
            regs0, dpp0, ax0 = sts[0]
            tr.regs = [r if all(st[0][k] == r for st in sts) else None
                       for k, r in enumerate(regs0)]
            tr.dpp = [d if all(st[1][k] == d for st in sts) else None
                      for k, d in enumerate(dpp0)]
            axes = dict(ax0) if all(st[2] == ax0 for st in sts) else {}
        else:
            axes = {}
            if ps and s not in w.funcs:
                tr.regs = [None] * 16
                # DPPs are only changed locally (lookup library) and restored
                # to the static app values; keep the static model
        for ins in blocks[s]:
            # --- memory operands ---
            for idx, op, acc in mem_operands(ins):
                if op[0] == "mem":
                    p, how = tr.resolve_mem(op[1])
                else:
                    p, how = tr.resolve_ind(op)
                    if p is not None:
                        how = how + "+ind"
                    elif op[2] == "d" and 0x400 <= (op[3] & 0x3FFF):
                        # [Rx+#disp] with unknown Rx: disp is usually an
                        # array/struct base (weak reference, extent unknown)
                        pb, hb = tr.resolve_mem(op[3])
                        fb = phys_to_file(pb)
                        if fb is not None and CAL_LO <= fb < CAL_HI and not (
                                0x0D0000 <= ins.pc < 0x0D1100):
                            refs.add(fb, "indexed", ins.pc, elem=1 if ins.byte else 2,
                                     evidence="[R%d+#%04X] %s" % (op[1], op[3], hb))
                f = phys_to_file(p)
                if f is not None and CAL_LO <= f < CAL_HI and ins.mnem not in ("JMPI", "CALLI"):
                    sz = 1 if ins.byte else 2
                    if ins.mnem in ("MOVBZ", "MOVBS"):
                        sz = 1
                    if ins.pc >> 16 == 0x0D and 0x0D0000 <= ins.pc < 0x0D1100:
                        continue   # inside the lookup library (generic access)
                    refs.add(f, "scalar", ins.pc, size=sz, evidence=how,
                             access=acc,
                             ram_mirror=bool(p is not None and CAL_RAM[0] <= p <= CAL_RAM[1]))
            # --- near -> far pointer conversion: SHR Rk,#14 on a known
            # near address (compiler idiom, page taken from DPP[addr>>14]) ---
            if (ins.mnem == "SHR" and ins.ops[1] == ("imm", 14)
                    and ins.ops[0][0] == "r" and tr.regs[ins.ops[0][1]] is not None):
                v = tr.regs[ins.ops[0][1]]
                pg = tr.dpp[v >> 14]
                if pg is not None:
                    f = phys_to_file(far(v, pg))
                    if f is not None and CAL_LO <= f < CAL_HI:
                        refs.add(f, "near-pointer", ins.pc,
                                 evidence="near %04X -> far %02X:%04X (SHR #14 idiom)" % (v, pg, v & 0x3FFF))
            # --- lookup calls ---
            if ins.mnem in ("CALLS", "CALLA", "CALLR") and ins.targets:
                t = ins.targets[0]
                L = lookups.get(t)
                if L:
                    _lookup(an, refs, tr, ins, t, L, axes)
                else:
                    _ptr_args(refs, tr, ins, t)
            tr.step(ins)
        exit_state[s] = (list(tr.regs), list(tr.dpp), dict(axes))
    _ptr_tables(an, refs)
    _fault_path_tables(an, refs)
    return refs


def _fault_path_tables(an, refs):
    """Fault-path descriptors in program constants (e.g. file 0x6D5A0,
    22-byte records): +2..+8 hold four consecutive near (DPP0) pointers to
    the u16 DTC code words c_dtc_<path>_0..3 in the calibration.  Detected by
    pattern (p, p+2, p+4, p+6 with p in the DPP0 window); inferred, the
    handler code (0x0AB27C/0x0AB46E/0x0AB666) receives the record in R13."""
    b = an.buf
    w = an.w
    w16 = lambda o: b[o] | (b[o + 1] << 8)
    o = 0x10000
    while o < 0x70000 - 8:
        if any((o + i) in w.owner for i in range(8)):
            o += 2
            continue
        p = w16(o)
        if p < 0x4000 and not p & 1 and p >= 0x100 and all(
                w16(o + 2 * k) == p + 2 * k for k in range(1, 4)):
            for k in range(4):
                f = phys_to_file(far(p + 2 * k, DPP_APP[0]))
                refs.add(f, "dtc-code", an.img.log(o + 2 * k), size=2,
                         evidence="near ptr quad in fault-path record @file %05X (inferred)" % (o - 2))
            o += 8
            continue
        o += 2


def _axis_info(an, f, elem):
    buf = an.buf
    n = buf[f] if elem == 1 else buf[f] | (buf[f + 1] << 8)
    return n


def _lookup(an, refs, tr, ins, t, L, axes):
    r12, r13 = tr.regs[12], tr.regs[13]
    rname = "%06X" % t
    if L[0] == "axis":
        _, axid, elem, interp = L
        if r12 is None or r13 is None:
            refs.unresolved.append({"call": ins.pc, "routine": rname, "why": "R12/R13 unknown"})
            axes.pop(axid, None)
            return
        f = phys_to_file(far(r12, r13))
        if f is None:
            refs.unresolved.append({"call": ins.pc, "routine": rname, "why": "ptr %X:%X" % (r13, r12)})
            return
        n = _axis_info(an, f, elem)
        refs.add(f, "axis", ins.pc, elem=elem, n=n, size=elem * (n + 1),
                 routine=rname, evidence="far R13:R12=%02X:%04X" % (r13, r12))
        axes[axid] = (f, n, elem)
        if axid == "X":
            pass
        return
    if L[0] == "table":
        _, dims, elem, interp = L
        if r12 is None or r13 is None:
            refs.unresolved.append({"call": ins.pc, "routine": rname, "why": "R12/R13 unknown"})
            return
        f = phys_to_file(far(r12, r13))
        if f is None:
            refs.unresolved.append({"call": ins.pc, "routine": rname, "why": "ptr %X:%X" % (r13, r12)})
            return
        x = axes.get("X")
        y = axes.get("Y") if dims == 2 else None
        kw = dict(elem=elem, routine=rname, evidence="far R13:R12=%02X:%04X" % (r13, r12))
        if x and (dims == 1 or y):
            nx = x[1]
            ny = y[1] if y else 1
            kw.update(nx=nx, ny=ny, size=elem * nx * ny,
                      x_axis=x[0], y_axis=y[0] if y else None)
        else:
            kw.update(dims_unknown=True)
        refs.add(f, "map" if dims == 2 else "curve", ins.pc, **kw)
        return
    # descriptor
    _, dims, ex, ey, et, interp = L
    if r12 is None:
        refs.unresolved.append({"call": ins.pc, "routine": rname, "why": "R12 unknown"})
        return
    p, how = tr.resolve_mem(r12)
    fd = phys_to_file(p)
    if fd is None:
        refs.unresolved.append({"call": ins.pc, "routine": rname, "why": "desc %04X unmapped" % r12})
        return
    b = an.buf
    w16 = lambda o: b[o] | (b[o + 1] << 8)
    toff, tpg, xoff, xpg = w16(fd), w16(fd + 2), w16(fd + 4), w16(fd + 6)
    ft, fx = phys_to_file(far(toff, tpg)), phys_to_file(far(xoff, xpg))
    fy = None
    if dims == 2:
        yoff, ypg = w16(fd + 8), w16(fd + 10)
        fy = phys_to_file(far(yoff, ypg))
    ev = "descriptor @file %05X (%s)" % (fd, how)
    if ft is None or fx is None or (dims == 2 and fy is None):
        refs.unresolved.append({"call": ins.pc, "routine": rname, "why": "bad descriptor %05X" % fd})
        return
    nx = _axis_info(an, fx, ex)
    refs.add(fx, "axis", ins.pc, elem=ex, n=nx, size=ex * (nx + 1), routine=rname, evidence=ev)
    ny = 1
    if dims == 2:
        ny = _axis_info(an, fy, ey)
        refs.add(fy, "axis", ins.pc, elem=ey, n=ny, size=ey * (ny + 1), routine=rname, evidence=ev)
    refs.add(ft, "map" if dims == 2 else "curve", ins.pc, elem=et, nx=nx, ny=ny,
             size=et * nx * ny, x_axis=fx, y_axis=fy, routine=rname, evidence=ev,
             descriptor=fd)
    refs.add(fd, "descriptor", ins.pc, size=12 if dims == 2 else 8, routine=rname,
             evidence="R12=#%04X (%s)" % (r12, how))


def _ptr_args(refs, tr, ins, t):
    """Far (offset, page) calibration pointers passed to other routines."""
    r = tr.regs
    for a, b in ((12, 13), (13, 14), (14, 15)):
        if r[a] is not None and r[b] is not None and r[b] in CAL_PAGES and r[a] < 0x4000:
            f = phys_to_file(far(r[a], r[b]))
            if f is not None and CAL_LO <= f < CAL_HI:
                refs.add(f, "pointer-arg", ins.pc, routine="%06X" % t,
                         evidence="R%d:R%d=%02X:%04X" % (b, a, r[b], r[a]))


def _ptr_tables(an, refs):
    """(offset, page) far pointers into the calibration stored in program
    constant data (not code)."""
    b = an.buf
    w = an.w
    for o in range(0x10000, 0x70000 - 3, 2):
        if o in w.owner or (o + 2) in w.owner:
            continue
        off = b[o] | (b[o + 1] << 8)
        pg = b[o + 2] | (b[o + 3] << 8)
        if pg in (0x1C, 0x1D, 0x1E, 0x1F) and off < 0x4000:
            f = phys_to_file(far(off, pg))
            refs.add(f, "data-pointer", an.img.log(o) or o, evidence="far ptr at file %05X" % o)


def to_json(an, refs):
    import bisect
    fl = sorted(an.w.funcs)
    def func_of(pc):
        k = bisect.bisect_right(fl, pc) - 1
        return fl[k] if k >= 0 else None
    out = {}
    for (f, kind), it in sorted(refs.items.items()):
        d = {"file": "0x%05X" % f, "kind": kind}
        for k in ("size", "elem", "n", "nx", "ny", "x_axis", "y_axis", "descriptor",
                  "dims_unknown", "ram_mirror"):
            if k in it and it[k] is not None:
                v = it[k]
                if k in ("x_axis", "y_axis", "descriptor"):
                    v = "0x%05X" % v
                d[k] = v
        d["code"] = ["0x%06X" % c for c in sorted(it["code"])]
        if kind not in ("data-pointer", "dtc-code"):
            d["functions"] = sorted(set("0x%06X" % func_of(c) for c in it["code"]
                                        if func_of(c) is not None))
        if it["routines"]:
            d["routines"] = sorted(it["routines"])
        if it.get("access"):
            d["access"] = "".join(sorted(set("".join(it["access"]))))
        d["evidence"] = sorted(it["evidence"])[:4]
        if it.get("conflicts"):
            d["conflicts"] = sorted(it["conflicts"])
        out.setdefault("0x%05X" % f, []).append(d)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("bin")
    ap.add_argument("--c166dis")
    ap.add_argument("--out")
    ap.add_argument("--listing")
    a = ap.parse_args()
    load_c166dis(a.c166dis)
    buf = open(a.bin, "rb").read()
    an = Analysis(buf)
    an.walk()
    refs = extract(an)
    kinds = Counter(k for (f, k) in refs.items)
    print("refs by kind", dict(kinds), "unresolved lookup calls", len(refs.unresolved))
    if a.out:
        doc = {
            "binary": os.path.basename(a.bin),
            "generator": "tools/c166_analysis.py (independent C166 disassembler c166dis)",
            "address_note": "keys are file offsets in the 512 KB image; code addresses are ECU bus (seg:offset) addresses",
            "cfg_stats": an.stats,
            "lookup_library_matches_430069": check_lookup_lib(buf)[0],
            "lookup_routines": {"%06X" % k: list(v) for k, v in LOOKUPS_430069.items()},
            "lookup_routine_fields": {"axis": ["kind", "axis", "elem_bytes", "interpolating"],
                                      "table": ["kind", "dims", "elem_bytes", "interpolating"],
                                      "desc": ["kind", "dims", "x_elem", "y_elem", "table_elem", "interpolating"]},
            "unresolved": refs.unresolved,
            "refs": to_json(an, refs),
        }
        with open(a.out, "w") as fh:
            json.dump(doc, fh, indent=1, sort_keys=False)
    if a.listing:
        write_listing(an, a.listing)


def write_listing(an, path):
    from c166dis.isa import format_insn
    w = an.w
    with open(path, "w") as fh:
        for pc in sorted(w.insns):
            i = w.insns[pc]
            if pc in w.funcs:
                fh.write("\n; ---- function %06X (callers %d)\n" % (pc, len(w.callers.get(pc, ()))))
            elif pc in w.leaders:
                fh.write("%06X:\n" % pc)
            fh.write("  %06X  %-10s %s\n" % (pc, i.raw.hex(), format_insn(i)))


if __name__ == "__main__":
    main()
