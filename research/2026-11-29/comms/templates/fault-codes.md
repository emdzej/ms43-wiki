# Fault codes

The MS43 fault memory, decoded the way the production SGBD **`MS430DS0.prg`** (rev 2.00) does it. The SGBD defines **168 fault locations** (table `FORTTEXTE`, excluding the `0x00` "---" and `0xXY` "unknown" rows) **[verified, SGBD]**. German texts are BMW's; the English column is a translation. Machine-readable: [`data/fault_codes.json`](https://github.com/emdzej/ms43-wiki/blob/main/data/fault_codes.json).

The **code** is the DS2 fault-location byte (`F_ORT_NR`). BMW tools and the WDS print it as *decimal (hex)*. For example, WDS's *"(036) 24 - main relay"* is location `0x24` *Hauptrelais* below. Unlike the BMS46, there is no index offset.

## Reading and clearing

| Job | Request | What it does |
|---|---|---|
| `FS_QUICK_LESEN` | `12 05 04 00` | header only: byte 3 = number of stored faults (`F_ANZ_NR`), bytes 4–5 = operating hours at last clear (`F_BSZ_ALT`), bytes 6–7 = operating hours now (`F_BSZ_AKT`). Both are big-endian × 0.1 h |
| `FS_LESEN` | `12 04 00`, `12 05 04 00`, then `12 05 04 01` (repeated) | full read: IDENT, header, then the entries. Each entry is returned raw as `F_HEX_CODE` (10 bytes) and decoded as below. The job repeats `04 01` while the ECU answers `0xA1` (busy) |
| `FS_SHADOW_LESEN` | `12 05 14 01` | shadow fault memory (BMW's second, internal store; exact semantics **[inferred]**), same decoding, with `F_LOGISTIK` instead of `F_LZ` |
| `FS_LOESCHEN` | `12 04 05` | clear the whole fault memory |
| `FS_SELEKTIV_LOESCHEN` | `12 05 04 00` / `04 01`, then `12 04 05` | arguments `FEHLER_0`…`FEHLER_9` (fault codes). The job reads the memory first and then issues the plain clear `05`. There's no per-code clear telegram **[inferred from the telegrams it sends]** |
| `PRUEFCODE_LESEN` | IDENT + AIF + fault memory | the "test code" bundle BMW tools store with a session |

Per entry `FS_LESEN` returns **[verified: result names; inferred: exact byte positions inside the 10-byte entry]**:

- `F_ORT_NR` / `F_ORT_TEXT`: fault location, looked up in `FORTTEXTE`.
- `F_ART_BYTE`: fault-type byte. Each of its 8 bits is decoded through `FARTMATRIX` into `F_ART1…8_TEXT`. Bit *n* selects column `A(n+1)_1` when set and `A(n+1)_0` when clear, and the text comes from `FARTTEXTE` **[verified, SGBD assembly]**. `F_VORHANDEN` is bit 6 (`0x40`).
- `F_HFK` (frequency) and `F_LZ` (logistic counter).
- `F_UW1…_NR/_TEXT/_EINH/_WERT`: environment conditions. The four condition ids per location come from `FORTTEXTE` columns `UW_1…UW_4`. Each id is resolved in `FUMWELTTEXTE` to a name, a unit and **value = raw × UWF_A + UWF_B**. `F_UW_ANZ` is fixed at 5 in the job, but the table only defines 4 per location.

`FORTMATRIX` has extra rows for the camshaft and crank sensor locations (`0x12`, `0x13`, `0x15`, `0x41`, `0x53`). They map a value (columns `0x00…0xF0`) to codes `0x01…0x04` and `0xA0…0xA6`, which aren't in `FARTTEXTE`. How `FS_LESEN` uses them isn't resolved here.

### Fault-type bits 4–7

Bits 4–7 mean the same for almost every location:

| Bit | Mask | Clear | Set |
|---|---|---|---|
| 4 | `0x10` | *Fehler ist nicht abgasrelevant* (not emissions-relevant) | *Fehler ist abgasrelevant* (emissions-relevant) |
| 5 | `0x20` | *Fehler nicht entprellt* (not debounced) | *Fehler entprellt* (debounced) |
| 6 | `0x40` | *Fehler momentan nicht vorhanden* (not present now) | *Fehler momentan vorhanden* (present now) |
| 7 | `0x80` | *statischer Fehler* (static) | *sporadischer Fehler* (sporadic) |

144 locations use exactly this set. 19 have no bit-4 text. `0x19` and `0x7C` use the variant *Fehler (nicht) abgasrelevant*, and `0xC4` uses *CARB-Fehler* as its bit-4 "set" text. The two SMG locations `0x81` and `0x86` define no texts for bits 4–7. Bits 0–3 are location-specific (short to B+, short to ground, open circuit, …) and are listed in the table below.

## Fault table

`0xE1` has the same text as `0xE0` in the SGBD, probably a copy-paste error in BMW's table.

<!-- GEN:faults -->

## Environment conditions (`FUMWELTTEXTE`)

The names are the firmware's variable names (`N_32` engine speed, `TCO` coolant temperature, `MAF` air mass, `VB` battery voltage, `LAM_1` lambda, …).

<!-- GEN:envs -->

## Fault-type texts (`FARTTEXTE`)

<!-- GEN:arttexte -->
