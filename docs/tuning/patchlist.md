# Community Patchlist v2.9.2

`Siemens_MS43_MS430069_Community_Patchlist_v2.9.2.xdf`, by the **MS4x Dev
Team** ([ms4x.net](https://www.ms4x.net)), written 2023-01-16. Download and
licence note on the [XDF page](/tuning/xdf). This page summarises what the
file contains, using its own descriptions. It is not a replacement for the
MS4x documentation.

::: warning 430069 only
The header says "Use only with software version MS430069". Every patch's
`basedata` matches the stock 430069 image byte for byte. On the 430066 image,
21 of the 55 entries with base data don't match, so the patches **cannot**
be applied to 430066. **[verified]**
:::

The XDF uses file offsets (`BASEOFFSET 0`, 512 KB). Contents: **27 patches**
(`XDFPATCH`, 67 entries), **31 tables**, **13 constants**, **2 flags** in 24
categories. Three categories are empty in v2.9.2: *No Lift Shift Parameters
– Not Implemented Yet*, *Injection Calculation Based on Fuel Factor*, *OBD
CVN Fix*. Parsed: [`data/patchlist.json`](https://github.com/emdzej/ms43-wiki/blob/main/data/patchlist.json).

## Where patches write

| Region | Patches | Checksum effect |
|---|---|---|
| Boot sector `0x3ED4–0x3F1F` | Clear Immobilizer Data | none (not covered); **needs bootmode** |
| Program, inside the CRC ranges (hooks, jumps, small code edits) | most `[PATCH]` items | **Program CRC** must be recomputed |
| Program `FF` gaps **outside** the CRC ranges: `0x3FCBA`, `0x3FD20`, `0x4A8D8–0x4AC13`, `0x4E000`, `0x6FFB0` | new routines (DS2 logging, LC/RAL, M cluster, MIL knock, OLM gauge), checksum bypass | none |
| `0x53BF8` (immobiliser bypass routine) | starts exactly where Program add-32 region 1 ends (`0x53BF7`) | Program CRC only |
| Calibration `0x70000–0x7EE17` | `[DATA]` items, default values, MAF tables | **Calibration CRC** |
| `0x73FFE` (calibration CRC block) | Checksum Bypass | none |

No patch touches either add-32 region. **[verified]** The new routines sit
in unused space outside every checksum, so only the small hooks change the
Program CRC. Any patch still needs a
[checksum fix](/layout/checksums#tool) before flashing, and program patches
need a program + calibration flash.

## Patches

Addresses are file offsets (430069). "Size" is the total number of bytes
written.

| Category | Patch | What it does (from its description) | Writes |
|---|---|---|---|
| Immobilizer Bypass | **[PATCH] Immobilizer Bypass** | Disables the ECU's immobiliser checks | jump `0x600D8` (`CALLS 0Dh,3BF8h`), 8-byte routine `0x53BF8`, `c_abc_inc_tout_imob` `0x70A6E` `02→00` |
| | [PATCH] Immobilizer Bypass DTC Fix | Fixes DTC 128 when the immobiliser is bypassed | `0x2E2F0` (4) |
| | [PATCH] Clear Immobilizer Data | Clears all immobiliser data so the ECU can be re-aligned with the EWS module via INPA. Requires bootmode flash | `0x3ED4` (0x4C × `FF`) |
| Checksum Bypass | **[PATCH] Checksum Bypass** | Disables both calibration checksums | `lc_swi_cal_mon_cks` `0x70E07` `01→A5`, `0x6FFB0` `00→A8`, code `0x63595` `84→94`, `0x73FFE` `0000→FFFF` |
| DS2 Logging Extensions | [PATCH] DS2 Baudrate Switch Engine Stopped Bypass | EXPERIMENTAL: allow baud-rate switching with the engine running | `0x25B84` (4, `NOP`s) |
| | **[PATCH] DS2 Logging Feature Enhancement** | New logging command `0B B0` that bundles the analog and digital blocks and adds per-cylinder ignition timing, bank-2 injector pulse width, calculated MAP, active VO table, filtered load, calculated gear, rear O2 / SA MAF / DMTL / fuel-cap voltages, RON adaptation, indexed torque | `0x25CC0`, `0x26A10`, new code `0x4A8D8–0x4AAF5` |
| | [PATCH] DS2 Speed Increase | ECU processes DS2 commands more often | `0x30016` (6) |
| Launch Control Deprecated | [PATCH] / [DATA] Remove Deprecated Launch Control | Removes the LC code/data of patchlist ≤ v2.5 | `0x58C14` (112), `0x4AACA` (68 → `FF`), `0x71316` (5) |
| M3/M5 Cluster LEDs | [PATCH] M Cluster LED Support | Drives the E46 M3 cluster's LED array (shift light / warm-up) | jump `0x55924`, code `0x3FCBA` (78) |
| | [DATA] M3 Cluster Default Values | LED switch points | `id_icl_n_led__n` `0x78520`, `id_icl_toil_led__n` `0x78519`, axes `ldpm_n_led` `0x74857`, `ldpm_toil_led` `0x7484F` |
| MAF Sensor Hack | [PATCH] MAF Sensor Hack 2048 kg/h / 4096 kg/h | Extends the airflow range; rescale via the bundled `id_maf_tab` tables (`0x70EC6`, 256 × 16-bit or 16 × 16) | `0x3B4C3`, `0x3B4E7` (`4E→3E` / `4E→2E`) |
| Boost Control Over Canister Purge Output | [PATCH] Boost Control | (no description) Forces min tables and linearises `ip_cppwm_cps__cppwm`, so the purge valve output can drive boost control; tables `ip_cppwm_min__n__maf` `0x7969C`, `ip_cppwm_min_cat_var__n__maf` `0x7978C`, `c_tco_min_cp` | `0x20320` (4), `0x795A2` (10) |
| Map Reduction | [PATCH] Map Reduction | Forces the `tco_1` tables for injection, ignition and VANOS (idle / part / full load) so fewer maps need tuning. `ip_tib__n__maf`, `ip_igab*` are still used under active faults | 6 × 64 bytes `A0` into `ip_fac_*_ivvt` / `ip_fac_cam_sp_*` (`0x76673–0x76AD7`) |
| Ignition Cut Limiter | [PATCH] Ignition Cut Limiter | Hard rev limit by zero dwell (warning: may damage coils, sprocket, exhaust); enable `c_conf_n_max_max_td` `0x71320` | `0x58524` (40) |
| Alpha/N | [PATCH] Alpha/N | Load from the MAF-substitute table `ip_maf_1_diag__n__tps_av` | `0x3B5E2`, `0x3B604`, `0x580B0` |
| MIL Knock Indicator | [PATCH] / [DATA] MIL Knock Indicator | Flashes the MIL on light/heavy knock; flags `lv_mil_knk_lv_1/2` (`0x707D0` bits 0/1), `c_t_max_knk_mil` `0x707D1` | `0x360EA` (30), code `0x3FD20` (66), `0x55830`, data `0x707D0` |
| Daniel_F. 430056 Update Fix | [PATCH] Daniel_F. 430056 Update Fix | Only for ECUs previously flashed with Daniel_F's 430056 that won't crank after a non-bootmode update to 430069 ("CHK5 Delete") | `0x6361E` (2) |
| E3x VSS Accuracy | [PATCH] E3x Vehicle Speed Sensor Accuracy Improvement | Skips the speed-signal division for differential-mounted sensors (E30/E34 swaps); set `c_vs_fac` ≈ 1096 pulses/km | `0x607F8` (2) |
| Fuel Cut Table Switch Over Cruise Control | [PATCH] … | Overrun maps for ignition and injection follow the cruise-control main switch instead of the AC relay | `0x2A3F2`, `0x2C968` |
| LC / NLS / RAL | **[PATCH] Launch Control & Rolling Anti Lag** | Launch control and rolling anti-lag | `0x58C14` (112), `0x2C75A`, new code `0x4AB60` (92), `0x4ABD0` (68) |
| | [DATA] LC & RAL Default Values | Default parameters at `0x71316–0x71323`: `c_tco_max_lc_nls_ral_iga_rtd`, `c_iga_rtd_lc_nls_ral`, `c_pvs_min_lc_nls`, `c_conf_lc` (0 off / 1 clutch / 2 clutch + cruise), `c_conf_lc_iga_rtd`, `c_n_max_lc`, `c_vs_max_lc`, `c_conf_ral`, `c_pvs_min_ral` | `0x71316` (14) |
| MAF Based Full Load Enrichment | [PATCH] MAF Based Full Load Enrichment | Full-load enrichment from an extended 16 × 12 `ip_ti_fl__n__maf` (`0x7BEE4`); other full-load functions triggered by a MAF threshold instead of pedal position | 8 hooks `0x2FF6C–0x6EA7A` |
| | [DATA] MAF Based FL Default Values – M54B30 | M54B30 defaults for the above | `0x75D6F` (40), `0x70C3E`, `0x7BEE4` (192) |
| CAN Bus Addons | [PATCH] Custom CAN – OLM Boost Gauge | Sends calculated manifold pressure on CAN for clusters with the oil-level-meter option (code `OELNIVEAU_M3 = aktiv`) | call `0x5594A`, routine `0x4E000` (26) |

## ECU Information tables

Read-only views, useful on any 430069 image:

| Table | Address | Shape |
|---|---|---|
| User Information Fields | `0x3C40` | 14 × 46 bytes ([UIF](/layout/memory-map#uif)) |
| UIF Vehicle Identification Number / Flash Date / Software / Service / Assembly Number | `0x3C40` / `0x3C4E` / `0x3C50` / `0x3C56` / `0x3C5A` | 14 rows, stride 46 |
| ECU Number | `0x3F80` | 8 ASCII |
| ISN Value | `0x3ED4` | 6 bytes |
| Softwareversion | `0x70042` | 6 ASCII |
| CAN Bus Initialization Table / ARBID Table | `0x6C494` / `0x6C496` | 16 × 15 / 15 × u16 |

The boot-sector tables (`0x3C40`, `0x3ED4`, `0x3F80`) sit at the same
addresses in the 430066 image as well. **[verified]**
