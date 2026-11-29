# Variants

## Dumps

Fingerprints and idents. Machine-readable: [`data/dumps.json`](https://github.com/emdzej/ms43-wiki/blob/main/data/dumps.json).

| File | Size | MD5 | SW | Checksums | What it is |
|---|---|---|---|---|---|
| `Siemens_MS43_MS430069_E46_M54B25_EU4_LHD.bin` | 512 KB | `7e9a0bd8f8bd0b0e49607afff90f8e04` | 430069 | all 6 ✓ | Community stock 430069 (E46 M54B25 EU4 LHD). Reference image for the 430069 XDFs and the patchlist: every patch's base data matches it. ISN area erased |
| `MS43_private_430069_CC.512KB.bin` | 512 KB | `9773254ec48e4e80b7e4cbab83146bd4` | 430069 | all 6 ✓ | Stock 430069 with UIF slots 2–14 erased |
| `MS43_private_430066_512KB.bin` | 512 KB | `6abdf9564886682534e2ef09b12861ea` | 430066 | all 6 ✓ | **The owner's ECU**, full read |
| `MS43_private_430066_512KB-JMGF.bin` | 512 KB | `e880e28e6daf8921050b85ed88fd3551` | 430066 | all 6 ✓ | 430066 read with boot-sector edits |
| `…_430066_512KB-JMGF-tunex.bin` | 512 KB | `e880e28e…` | 430066 | all 6 ✓ | Identical to `-JMGF` |
| `MS43_private_430066_64KB.bin` | 64 KB | `ee0064a0fc91be10e39f0702ffd77edb` | 430066 | #4, #6 ✓ | Calibration of the owner's ECU |
| `MS43_calibration.bin`, `test.bin` | 64 KB | `ee0064a0…` | 430066 | #4, #6 ✓ | Identical to the 64 KB file above |

### Idents

| Field | Offset | 430069 image | 430066 (owner) |
|---|---|---|---|
| Cal data-set id | `0x70000` | `C7697518` | `c666f528` |
| SW number | `0x70008` | `430069` | `430066` |
| Cal ident × 3 | `0x70010` | `1114300069010000` | `1114300066010000` |
| Cal file name | `0x70040` | `ca430069.DAT` | `ca430066.DAT` |
| Program ident | `0x6FFB2` | `43290010 430069 6577355117-- 111430536901`×3 | `43281010 430066 6577355116-- 111430536601`×3 |
| HW number × 6 | `0x6FE80` | `7551615` | **`7545150`** |
| Factory ident | `0x3F80` | `5WK90027--0102341359MS43…` | `5WK90026--0944310553MS43…` |
| Boot block 2 ident | `0x869A` | `6577355402--` | `6577355404--` |
| Boot code | `0x0000–0x308D` | identical, Boot CRC `C6D5` | identical |
| ISN (`0x3ED4`, 6 bytes) | `0x3ED4` | erased (`FF`) | present |
| UIF slots used | `0x3C40` | 14 | 14 |

The 430069 image comes from a different ECU (`5WK90027`) than the owner's
(`5WK90026`). Its program carries HW number `7551615`; the owner's 430066
program carries `7545150`. **[verified strings]** Whether a 430069 program
from a `7551615` unit is accepted on a `7545150` unit over DS2 was not tested.

## What CC and JMGF changed

**CC** (`…_430069_CC`): relative to the stock 430069 image, 13 runs of 13 bytes
(`0x3C6E–0x3EA2`), i.e. **UIF slots 2–14 erased to `FF`**. Program,
calibration, ISN area (still erased) and every factory ident, including the
donor's `5WK90027` ident, are identical to the stock 430069 file. **Not a tune.** It is a
clean 430069 image named for this car. **[verified]**

**JMGF** (`…_430066_512KB-JMGF`, and the byte-identical `-JMGF-tunex`):
relative to the owner's 430066 read, 664 bytes differ, all in the boot sector
`0x3C6E–0x3F63`:

| Range | Change |
|---|---|
| `0x3C6E–0x3EA2` | UIF slots 2–14 erased (as in CC) |
| `0x3F00–0x3F1F` | `FF` → `FFFE FFFF FFFF FFFF FFFE FFFE FFFF FFFF` × 2 (inside the ISN area `0x3ED4–0x3F1F`; the 6-byte ISN at `0x3ED4` is untouched) |
| `0x3F20` | `"REGENSBU"` written (present in the 430069 factory image, erased in the 430066 read) |
| `0x3F50–0x3F5B` | `"6577355404--"` written, matching boot block 2's ident at `0x869A` |
| `0x3F5C–0x3F63` | 8 bytes `04D49EAD70E6D330` written (430069 image: `B4774DC054237DB2`) |

Program and calibration are **byte-identical** to the base read, and all six
checksums are unchanged. So **JMGF is not a tune**, despite the `-tunex` name.
The edits restore a factory-style boot ident block (`0x3F20–0x3F63`) and
reset the UIF history. That is the kind of image prepared for a **bootmode
(JMG-style) full-flash write**, where the boot sector is rewritten.
**[inferred]** Boot code reads `0x3F5C–0x3F5F` (see
[Memory map](/layout/memory-map#boot-0x00000-0x0ffff)). Where those 8 bytes
come from is unknown, so don't fabricate them for another ECU.

## 430066 vs 430069

**Same family, different build.** **[verified]**

- Identical boot code (`0x0000–0x308D`), identical checksum scheme and table
  offsets (`0x6FDAE`, `0x6FDE0`, `0x73FE0`, `0x72FFC`), identical region layout
  and same number of CRC regions (6 program, 2 calibration).
- Program: only 62% of bytes match at the same offset. Of non-`FF` 64-byte
  chunks of 430069, 14–38% per 64 KB block are found verbatim in 430066,
  mostly at the same offset, the rest shifted by small amounts. Code
  differs throughout, and absolute addresses inside the code move with it.
  The CRC block ends differ (`0x3FCB9` vs `0x3FBC5`, `0x4A8CB` vs `0x4A7F3` …).
- Boot block 2 (`0x8000–0xBF50`) differs too (`…402` vs `…404`).

### Calibration layout: shifted

A byte-level alignment of the two calibrations (difflib, 61 matching blocks
≥ 8 bytes covering 64 603 of 65 536 bytes) was used to locate every 430069
XDF item in the 430066 calibration:

| Result | Items |
|---|---|
| Same address | 401 |
| **Shifted** (−14 … +10 bytes) | **3210** |
| Not found verbatim (value changed, or item absent) | 92 |

The shift is piecewise constant over 24 segments, for example:

| 430069 range | Shift in 430066 |
|---|---|
| `0x70042–0x70217` | 0 |
| `0x70218–` (DTC table) | −8 |
| `0x702F8–` | +8 |
| `0x7077E–0x70E3D…` | +2 … +10 (several steps) |
| `0x72FFC` (checksums) | 0 |
| `0x74189–` (maps) | −5 |
| `0x74B2A–` | −4 |
| `0x78005–` | −5 |
| `0x79206–` | −6 |
| `0x7946E–` | −14 |
| `0x7C000–0x7EE17` | 0 |

The strings in the map area show it directly: `0x75DB0` (430069) = `0x75DAC`
(430066). **[verified]** The per-item mapping is **[inferred]**: data
alignment can misplace a short item whose bytes repeat nearby.

**Consequence:** the 430069 XDF addresses are wrong for 87% of items on a
430066 file. Do **not** open a 430066 calibration with the 430069 XDF and
edit. The 430064 XDF is worse (see [below](#xdf-430064-vs-430069)). The usual
route is to flash 430069 (program + calibration) and use the 430069 XDF, or to
rebase the 430069 XDF onto 430066 with the alignment above. Each of the 92
unlocated items would then need checking by hand.

The patchlist says "Use only with software version MS430069", and its 430069
base data doesn't match the 430066 image at 21 of the 55 entries that carry
base data. Those include the immobiliser-bypass jump, the checksum-bypass switch, the ignition cut,
fuel-cut switch, LC/RAL and MAF full-load hooks. **[verified]**

## XDF 430064 vs 430069

| | 430069 XDF | 430064 XDF |
|---|---|---|
| Tables / constants | 1447 / 2256 (3703) | 1437 / 2178 (3615) |
| Categories | 61 | 61 (same names) |
| Titles in common | 3611 | 3611 |
| Only in this XDF | 91 (new plausibility/CAN DTCs: `*_ftl_can`, `*_tia_plaus`, `*_tco_ex_plaus`, `*_tco_stuck`, `c_tam_*` …) | 2 (`c_maf_max`, `c_r_ls_open_up_min_diag`) |
| Same address | 447 | |
| Moved | 3164, by −691 … +552 bytes in 78 segments (mostly +16 … +272) | |
| Shape / scaling differences | 0 among common items | |

So 430064 → 430069 inserts calibration data throughout, while dimensions and
conversions stay the same. Compared with 430066, the 430064 XDF puts only 266
items at the right address (the 430069 XDF: 401). **Neither XDF fits 430066
as is. 430069's is far closer** (shifts of at most 14 bytes, versus hundreds).
