# ms43-wiki

Source for **https://ms43-wiki.bimmerz.app**: memory map, checksums, map catalogue,
code-vs-XDF coverage, DS2, fault codes, pinout and flashing for the Siemens MS43 DME
(BMW M54).

```bash
pnpm install
pnpm generate     # regenerate docs/maps/* from data/
pnpm docs:dev
```

- `data/`: parsed XDFs, code references, coverage, SGBD jobs, fault codes, pinout, dump fingerprints
- `tools/`: `ms43_checksum.py` (verify / fix), `parse_xdf.py`, `c166_analysis.py` + `xdf_coverage.py`.
  The analysis needs the separate C166 disassembler (`--c166dis <dir>` or `$C166DIS`); CI doesn't.
- `docs/public/xdf/`: XDFs by the [MS4x community](https://www.ms4x.net), redistributed with credit
- `research/`: scratch scripts and intermediate outputs (provenance)

No firmware binaries are committed (`*.bin` is gitignored).
