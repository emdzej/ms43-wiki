#!/usr/bin/env python3
"""
Generate the map-catalogue pages of the MS43 wiki.

    python3 -I scripts/generate_site.py

Inputs (data/):
    xdf_430069.json   the community 430069 XDF parsed by tools/parse_xdf.py
    coverage.json     code-vs-XDF coverage (tools/xdf_coverage.py), optional

Outputs (docs/):
    maps/index.md, maps/<category>.md, .vitepress/maps-sidebar.json
"""
import json
import re
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
DOCS = ROOT / "docs"
CAL_BASE = 0x70000  # 64 KB calibration file offset 0 = 512 KB offset 0x70000

XDF = json.loads((DATA / "xdf_430069.json").read_text())
COV_PATH = DATA / "coverage.json"
COV = json.loads(COV_PATH.read_text()) if COV_PATH.exists() else None


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-") or "none"


def esc(s):
    return (s or "").replace("|", "/").replace("\n", " ").replace("<", "&lt;").strip()


def code_status():
    """XDF title -> code status from coverage.json (absent = referenced by code)."""
    if not COV:
        return {}
    st = {}
    for x in COV.get("xdf_only_weak_refs", []):
        st[x["title"]] = "weak"
    for x in COV.get("xdf_unreferenced", []):
        st[x["title"]] = "unreferenced"
    for x in COV.get("mismatches", []) + COV.get("partially_covered", []):
        for t in ([x["xdf_title"]] if x.get("xdf_title") else x.get("xdf", [])):
            st[t] = "mismatch"
    return st


STATUS_MARK = {"used": "✓", "weak": "ptr", "unreferenced": "—", "mismatch": "⚠"}


def dims(x):
    if x["kind"] == "constant":
        return "scalar"
    r, c = x.get("rows", 1), x.get("cols", 1)
    return "%d × %d" % (r, c) if r > 1 and c > 1 else "%d" % max(r, c)


def axis(x):
    out = []
    for k in ("x", "y"):
        a = (x.get("axes") or {}).get(k)
        if a and a.get("link_title"):
            out.append("%s: `%s`" % (k.upper(), a["link_title"]))
    return ", ".join(out)


def main():
    items = XDF["items"]
    status = code_status()
    by_cat = defaultdict(list)
    for x in items:
        for c in x.get("categories") or ["(none)"]:
            by_cat[c].append(x)
    cats = sorted(by_cat, key=lambda c: (-len(by_cat[c]), c))

    out = DOCS / "maps"
    out.mkdir(parents=True, exist_ok=True)
    for f in out.glob("*.md"):
        f.unlink()

    idx = ["# Map catalogue", "",
           "Every item in the community **430069** XDF (`Siemens_MS43_430069_512K.xdf`, by the",
           "[MS4x community](https://www.ms4x.net)), grouped by its XDF category. Generated",
           "from `data/xdf_430069.json` by `scripts/generate_site.py`.", "",
           "- **File** = offset in a 512 KB image. **Cal** = offset in a 64 KB calibration file (File − `0x70000`).",
           "- Addresses are for **430069**. On 430066 most items move (see [Variants](/layout/variants)).",
           "- Items in two categories are listed under both.", ""]
    if status:
        idx += ["- **Code**: ✓ read by the 430069 program, **ptr** reached only through a pointer table,",
                "  **—** no reference found, **⚠** size/axis disagrees with the code. See [XDF coverage](/research/coverage).", ""]
    idx += ["%d items: %d tables/curves, %d constants." % (
        len(items), sum(1 for x in items if x["kind"] == "table"), sum(1 for x in items if x["kind"] == "constant")), "",
        "| Category | Items | Tables | Constants |", "|---|---|---|---|"]
    sidebar = []
    for c in cats:
        xs = by_cat[c]
        idx.append("| [%s](/maps/%s) | %d | %d | %d |" % (
            c, slug(c), len(xs), sum(1 for x in xs if x["kind"] == "table"),
            sum(1 for x in xs if x["kind"] == "constant")))
        sidebar.append({"text": "%s (%d)" % (c, len(xs)), "link": "/maps/%s" % slug(c)})
        hdr = "| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description |"
        sep = "|---|---|---|---|---|---|---|---|---|"
        if status:
            hdr = hdr[:-1] + " Code |"
            sep += "---|"
        page = ["# %s" % c, "", "%d items from the 430069 XDF. [All categories](/maps/)." % len(xs), "", hdr, sep]
        for x in sorted(xs, key=lambda x: int(x["address"], 16)):
            a = int(x["address"], 16)
            typ = "%s%d %s" % ("s" if x.get("signed") else "u", x.get("bits", 8), x.get("endian", ""))
            row = "| `%s` | %s | `0x%05X` | %s | %s | %s | `%s` | %s | %s |" % (
                esc(x["title"]), x["kind"], a,
                "`0x%04X`" % (a - CAL_BASE) if CAL_BASE <= a < CAL_BASE + 0x10000 else "—",
                dims(x), typ.strip(), esc(x.get("math", "")), axis(x), esc(x.get("description", "")))
            if status:
                row = row[:-1] + " %s |" % STATUS_MARK[status.get(x["title"], "used")]
            page.append(row)
        (out / ("%s.md" % slug(c))).write_text("\n".join(page) + "\n")
    (out / "index.md").write_text("\n".join(idx) + "\n")
    (DOCS / ".vitepress" / "maps-sidebar.json").write_text(json.dumps(sidebar, indent=2) + "\n")
    print("items: %d, categories: %d%s" % (len(items), len(cats), ", coverage merged" if status else ""))


if __name__ == "__main__":
    main()
