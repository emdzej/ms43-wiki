# Credits

## The MS4x community ([ms4x.net](https://www.ms4x.net))

The **MS4x Dev Team** and contributors wrote the TunerPro definitions for the
MS43 (`Siemens_MS43_430069_512K/64K.xdf`, `Siemens_MS43_430064_512K.xdf`) and
the **Community Patchlist** (`MS430069 Community Patchlist v2.9.2`). They are
the reference this wiki checks against, and they are redistributed unmodified
on the [XDF page](/tuning/xdf) for convenience. Their licence is not stated in
the files; all rights remain with their authors. Get the current versions
from [ms4x.net](https://www.ms4x.net).

## BMW / Siemens

The SGBD (`MS430DS0.prg` and related) job and fault-code tables are the basis
of the [DS2](/communication/ds2) and [fault-code](/communication/fault-codes)
pages.

## This wiki adds

- An independent C166 disassembler and a code-vs-XDF [coverage check](/research/coverage)
- The memory map, checksum documentation and a verify/fix tool
- Variant comparison (430066 vs 430069) and dump fingerprints
- MS43 read/write support in [nfsx](/tools/nfsx)

Maintained by [emdzej](https://github.com/emdzej). Corrections welcome: [open an issue](https://github.com/emdzej/ms43-wiki/issues).
