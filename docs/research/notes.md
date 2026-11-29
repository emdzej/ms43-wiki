# Research notes

Provenance, method and open questions. Written 2026-11-29.

## Sources

| Source | Used for |
|---|---|
| MS4x community XDFs: `Siemens_MS43_430069_512K/64K.xdf`, `Siemens_MS43_430064_512K.xdf`, Community Patchlist v2.9.2 | The [map catalogue](/maps/), the [coverage](/research/coverage) reference, [patchlist](/tuning/patchlist) |
| Community stock `430069` image (E46 M54B25 EU4 LHD) | Primary analysis target: every XDF and patchlist base value matches it |
| A private `430066` full read and its 64 KB calibration read | Variant comparison (430066 vs 430069), checksum validation |
| `430069_CC` and `430066_JMGF` images | Boot-sector diffs only (UIF / ident edits). Neither is a tune |
| SGBD `MS430DS0.prg` (rev 2.00), `Ms43_sp2.prg`, INPA `ms430.ipo` | [DS2](/communication/ds2), [fault codes](/communication/fault-codes) |
| WDS pin-assignment pages (A6000, E46) | [Pinout](/pinout) |
| [nfsx](https://github.com/emdzej/nfsx) source and docs | Checksums (five of six), [flashing](/communication/flashing) sequence |

No firmware binaries are published here. The private dump's ISN is redacted.

## Method

1. **Fingerprinting and diffs** of every dump: MD5, idents, UIF records, region-by-region diffs (see `data/dumps.json`).
2. **Checksums**: the nfsx implementation was ported to `tools/ms43_checksum.py` and checked on every dump. A sixth checksum (word sum over `0x8000–0xBFF7` at `0xBFF8`) was found that nfsx doesn't check.
3. **Disassembly** with an independent C166 disassembler (to be published separately). It was validated on 68 known test vectors and decodes 97.9% of the program area with zero invalid opcodes. A recursive walk from the vectors and switch tables, plus heuristic entry points, gives 1,763 functions.
4. **Addressing model**: DPP0 is fixed at the calibration page and DPP1 at the program constants. The interpolation library at `0x0D0002–0x0D10EB` takes far or near descriptors. From this, every lookup call site, axis and scalar read in the calibration area was extracted to `data/code_refs.json`.
5. **Coverage**: code references were compared with the 430069 XDF item by item and byte by byte (`data/coverage.json`, see [XDF coverage](/research/coverage)).

## Open questions

- **A 430066 XDF.** 430066 is the same program family (identical lookup library), but most maps and axes in `0x74000–0x7BFFF` sit a few bytes away from their 430069 addresses. The two calibrations are already aligned (`research/2026-11-29/layout/`), so a rebased XDF is the next step.
- **45 code-read items missing from the XDF**, mostly scalars plus a few maps and curves. Their functions are guesses (see [coverage](/research/coverage)).
- **The 16 unresolved lookup sites and the 33 tables of unknown size** are reached through records the analysis doesn't follow yet.
- **The RAM copy of the calibration** at `0x50000`: it is copied at init but no reader was found.
- **Hardware details** (C167CR vs CS, flash part) are inferred; see [Hardware](/hardware).
- **Bootmode** recovery is documented as bench-verified on an MS42 only.
