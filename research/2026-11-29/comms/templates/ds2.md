# DS2 protocol

The MS43 speaks BMW **DS2** on the K-line: 9600 baud, 8 data bits, even parity, 1 stop bit, ECU address **`0x12`** **[verified]**.

Everything on this page comes from the production SGBD **`MS430DS0.prg`** (*MS 43.0 fuer M54 mit EWS 3*, rev 2.00, 230 jobs). It was decompiled with [ediabasx](https://github.com/emdzej/ediabasx): `ediabasx decompile --source MS430DS0.prg` for near-source, and without `--source` for assembly. Request telegrams were recovered by tracing how each job patches its template before `xsend`. Unless a row says otherwise, the telegrams and layouts below are **[verified, SGBD]**: they are what the SGBD sends and parses, not captures from a car. The full data set (jobs, arguments, results, telegrams, status-block fields) is in [`data/sgbd_jobs.json`](https://github.com/emdzej/ms43-wiki/blob/main/data/sgbd_jobs.json).

## Framing

```
[ADDR] [LEN] [CMD …] [XOR]
```

`LEN` is the total frame length, including `ADDR` and `XOR`. `XOR` is the XOR of all preceding bytes. Telegrams in the tables below omit the `XOR`. EDIABAS appends it. Examples with checksum:

```
12 04 00 16                 IDENT
12 05 0B 03 1F              live-data block
12 09 06 00 07 00 00 08 12  read 8 bytes at 0x070000 (STATUS_DATENSATZ)
```

The line is half-duplex, so every transmitted byte echoes back. The response is `[12] [LEN] [STATUS] [data…] [XOR]`. **Byte offsets on this page are frame offsets** (0 = address, 1 = length, 2 = status, 3 = first data byte), as the SGBD indexes them.

The SGBD's `INITIALISIERUNG` sets EDIABAS concept 6 (DS2) at 9600 baud. It does this with `xsetpar(06 00 80 25 12 00 00 00 00 00 D0 07 64 00 14 00 00 00)`, i.e. 16-bit LE words `0x0006, 0x2580 (9600), 0x0012, 0, 0, 0x07D0 (2000), 0x0064 (100), 0x0014 (20), 0`. The last words read as timing values in ms **[inferred]**.

### Status byte (`JOBRESULT`)

<!-- GEN:jobresult -->

`0xA1` is "busy, repeat". Several jobs (`SEED_KEY`, `FS_LESEN`) loop on it. The `0x01`…`0x06` codes are function-specific results that system checks and actuator tests return in the status position.

### Baud rate

The SGBD only uses 9600. nfsx switches the MS43 to a higher rate with DS2 `0x91` (`91 00 96 00 01` = 38400; also 19200, 62500 and 125000) before bulk reads and writes, and switches back to 9600 afterwards **[verified in nfsx code; nfsx default is 38400]**. See [Flashing](/communication/flashing#_3-baud-switch).

## Command bytes

| CMD | Use in `MS430DS0` | Jobs |
|---|---|---|
| `00` | IDENT | `IDENT`, also called first by many jobs |
| `04 00` / `04 01` | fault memory: header / quick read, then entries | `FS_QUICK_LESEN`, `FS_LESEN`, `FS_SELEKTIV_LOESCHEN` |
| `05` | clear fault memory | `FS_LOESCHEN` |
| `06` | read memory: `06 <seg> <A23..A0> <N>` | `SPEICHER_LIN_LESEN`, `AIF_LESEN`, `STATUS_DATENSATZ`, `ECU_CONFIG` |
| `07 <sub>` | programming / protected functions (after `SEED_KEY`): `12` crank-sensor fault reset, `27` EWS start-value alignment. nfsx adds `02` write, `06` erase, `0F` poll | `KW_GEBER_FEHLER_RUECKSETZEN`, `MEHRFACHSTARTWERTABGLEICH` |
| `0A` | coding checksum | `STATUS_CODIER_CHECKSUMME` |
| `0B <blk>` | status blocks (live data), see below | `STATUS_*` |
| `0B 02 0E 00 00 <ch>` | raw ADC channel | `STATUS_*_ADC`, lambda voltages |
| `0D` | system addresses (pointer table) | `AIF_LESEN`, `IDENT_AIF` |
| `0E` / `0F` | read / write test stamp (Prüfstempel, 3 bytes) | `PRUEFSTEMPEL_LESEN/_SCHREIBEN` |
| `14 01` | shadow fault memory | `FS_SHADOW_LESEN` |
| `22 <id> …` | start actuator test / system check | `STEUERN_*`, `START_SYSTEMCHECK_*` |
| `23 <id>` | stop actuator / function (`00` = all **[inferred]**) | `DIAGNOSE_STOP`, `STOP_SYSTEMCHECK_SEK_LUFT` |
| `2B <id>` | read system-check result | `STATUS_SYSTEMCHECK_*`, `LESEN_SYSTEMCHECK_*` |
| `40` / `41` / `42` | trim value read / adjust / store (`01` CO, `02` idle, `0A` consumption) | `*_ABGLEICH_*` |
| `43 <m1> <m2>` | delete adaptations (bit mask) | `ADAPT_*_LOESCHEN` |
| `44 <id>` | delete counters (`02` pedal misuse, `03` cruise-control cut-off) | `FUSSHEBELFEHLBEDIENUNG_LOESCHEN`, `ABSCHALTBEDINGUNG_FGR_LOESCHEN` |
| `6C` / `6D` | EWS 3 sync mode set / status | `STEUERN_SYNC_MODE`, `STATUS_SYNC_MODE` |
| `90 42 4D 57 <z>` | seed request (`"BMW"` + random index). `90 k0 k1 k2 k3` = key | `SEED_KEY` |
| `9E` | keep diagnosis alive | `DIAGNOSE_AUFRECHT` |
| `9F` | end diagnosis | `DIAGNOSE_ENDE` (sends `41 0A 00` first) |

## Identification

### IDENT (`12 04 00`)

`IDENT` cuts ASCII fields out of the response frame (offset, length) **[verified, SGBD assembly]**:

| Frame bytes | Result | Meaning |
|---|---|---|
| 3–9 | `ID_BMW_NR` | BMW part number (e.g. `7545150`) |
| 10–11 | `ID_HW_NR` | hardware number |
| 12–13 | `ID_COD_INDEX` | coding index |
| 14–15 | `ID_DIAG_INDEX` | diagnosis index |
| 16–17 | `ID_BUS_INDEX` | bus index |
| 18–19 / 20–21 | `ID_DATUM_KW` / `ID_DATUM_JAHR` | manufacturing week / year |
| 22–31 | `ID_LIEF_NR` | supplier number |
| 32–33 | `ID_SW_NR` | software number |
| 34–35 | `ID_AI_NR` | change index |
| 37– | `ID_PROD_NR` | production number (length not confirmed) |

`IDENT` also returns MoTest parameters (`ID_MOTOR`, `ID_LAMBDA_STEREO`, `ID_OBD2`, `ID_SG_HERSTELLER`, …) and `ID_EWS_SS`. These come from constants in the job, not from the response.

### System addresses (`12 04 0D`)

`0D` returns a table of 24-bit pointers, the same scheme as the BMS46 and MS42:

- **Bytes 63–65**: address of the AIF (application info field). `AIF_LESEN` reads 46 bytes (`0x2E`) from there with `06` and decodes the VIN, date, ZB number, programming-device serial, mileage and programming count **[verified, SGBD]**.
- **Bytes 57–59**: hardware-reference pointer. nfsx reads 8 bytes from it and uses the first six (`111430` on MS43) to tell MS43 from MS42 (`111011`) and GS20 **[verified, nfsx]**.

### Calibration reads

Two jobs read the calibration flash directly with `06`:

- `STATUS_DATENSATZ`: `12 09 06 00 07 00 00 08` returns 8 bytes at `0x070000`, the name of the applied data set.
- `ECU_CONFIG`: reads `0B 94` (variant bits, below), then 1 byte at `0x070947` **[inferred: used for `EGS_VORHANDEN`]**.

`SPEICHER_LIN_LESEN` is a generic `06` read: arguments are a 24-bit address and a byte count.

## Live data

### Status blocks (`12 05 0B xx`)

Each `STATUS_*` job looks up its field in the SGBD table `BETRIEBSWTAB`, sends the block request and scales one field. **Value = raw × factor + offset**. Types: `u8`/`s8`, `u16be`/`s16be` (high byte first), `u16le`/`s16le`, `bit`. Signedness of `s8` is read from the decoder (`fix2flt` of a byte register) **[inferred]**. `STATUS_MESSWERTEBLOCK` returns all `0B 03` fields at once.

Units are the SGBD's (`GradKW` = °crank, `GradDK` = ° throttle, `GradPWG` = ° pedal). Rows for `0B 96` and `0B A2` are in `MS430DS0`'s table, but only `Ms43_sp2.prg` has jobs that read them.

<!-- GEN:blocks_0b -->

### Switch inputs (`12 05 0B 04`): `STATUS_DIGITAL`

Table `BITS`. `BYTE` is counted from the first data byte, i.e. frame offset 3 **[inferred]**. A flag is set when `(byte & MASK) == VALUE`.

<!-- GEN:bits_digital -->

### Cruise-control cut-off conditions (`12 05 0B 05`): `STATUS_FGR_ABSCHALTUNG`

<!-- GEN:bits_fgr -->

### Variant configuration (`12 05 0B 94`): `ECU_CONFIG`, `ABGAS_VARIANTE_LESEN`

Here `BYTE` is a frame offset: the SGBD comment for `CONFIG_GE` says "Byte1 / 0x10" for the table's byte 3.

<!-- GEN:bits_config -->

### OBD readiness (`12 05 0B A3`): `STATUS_DIGITAL_OBDII`

<!-- GEN:bits_obd -->

`STATUS_KM_MIL` reads distance with MIL on from the same block (bytes 7–8, km).

### ADC channels (`12 09 0B 02 0E 00 00 <ch>`)

The response is a 16-bit big-endian raw ADC value at bytes 3–4, scaled × 0.0048828 V (`V_ADC_IN`, 10-bit over 5 V). `STATUS_PWG_POTI_SPANNUNG` and `STATUS_MDK_POTI_SPANNUNG` read two channels each (sensor 1 and 2).

<!-- GEN:adc -->

## Actuator tests (`12 xx 22 <id> …`)

`22 <id> <value>` starts a test. `DIAGNOSE_STOP` (`23 <id>`) ends one, and `23 00` probably ends all of them **[inferred]**. `xx` bytes come from the job argument. Where `BETRIEBSWTAB` gives an encoding, the SGBD sends `round(value / factor)`. For example, `STEUERN_E_LUEFTER` sends duty % / 0.39063. On/off arguments are `00`/`FF` (`STEUERN_DISA`: `00` off, `FF` on). `STEUERN_EV_n` (no argument) fires injector *n* with the template's fixed `5D 0A`. The `_ARG` variants take an on-time (`TI_DS2`, 0–2.72 ms, ÷ 0.0106667) and a period (`TP_TI_DS2`, 0–2550 ms, ÷ 10). `STEUERN_EV_n_AUS` cuts injector *n* with a bit mask (`01`…`20`) via id `82`.

<!-- GEN:actuators -->

Ids `A0`–`A3` start VANOS adjustment-time and leak tests, whose results are read with `2B A0`–`A3`. `A4`/`A5` set intake/exhaust cam targets and `A6`/`A7` drive the VANOS valves directly.

## System checks (`22 xx` start, `2B xx` result)

`START_SYSTEMCHECK_*` sends `12 05 22 <id>`. The matching `STATUS_/LESEN_SYSTEMCHECK_*` reads `12 05 2B <id>`, and the status byte probably carries `0x05` (not started) / `0x06` (finished, data valid) from `JOBRESULT` **[inferred]**. Ids: `01` purge valve (TEV), `02` secondary air, `03` tank leak (DMTL), `04` lambda heaters, `05` misfire / running roughness, `06` swapped lambda sensors. Result layouts:

<!-- GEN:blocks_other -->

## Adaptation resets (`12 06 43 <m1> <m2>`)

Bit masks recovered from the job code **[verified, SGBD]**:

| Job | Telegram | Resets |
|---|---|---|
| `ADAPT_LOESCHEN` | `12 06 43 FF FF` | everything |
| `ADAPT_LAUFUNRUHE_LOESCHEN` | `12 06 43 80 00` | running roughness (misfire segment adaptation) |
| `ADAPT_SCHLIESSZEIT_LOESCHEN` | `12 06 43 40 00` | dwell (closing time) |
| `ADAPT_LM_SENSOR_LOESCHEN` | `12 06 43 10 00` | air-mass sensor |
| `ADAPT_DROSSELKLAPPE_LOESCHEN` | `12 06 43 08 00` | throttle |
| `ADAPT_LAMBDA_LOESCHEN` | `12 06 43 04 00` | mixture (lambda) |
| `ADAPT_LEERLAUF_LOESCHEN` | `12 06 43 02 00` | idle |
| `ADAPT_KLOPFREGELUNG_LOESCHEN` | `12 06 43 01 00` | knock control |
| `ADAPT_VARIANTEN_LOESCHEN` | `12 06 43 00 01` | learned variant (configuration) |

Related: `KW_GEBER_FEHLER_RUECKSETZEN` runs `SEED_KEY`, then `12 09 07 12 00 00 00 00` (crank sensor fault / segment reset). `FUSSHEBELFEHLBEDIENUNG_LOESCHEN` (`44 02`) and `ABSCHALTBEDINGUNG_FGR_LOESCHEN` (`44 03`) clear counters. `Ms43_sp2` adds `MOMENTEN_EINGRIFF_LOESCHEN` (`12 04 44`).

## Trim adjustments

`40 <id>` reads, `41 <id> <value>` adjusts temporarily, `42 <id>` stores. Ids: `01` CO trim, `02` idle speed, `0A` consumption (fuel-consumption display correction). `VERBRAUCH_ABGLEICH_LESEN` reads `C_DS2_FCO_FAC` from `12 05 40 0A`, byte 3, `s8` × 0.001. `VERBRAUCH_ABGLEICH_PROGRAMMIEREN` sends nothing in this SGBD revision (stub). `DIAGNOSE_ENDE` sends `41 0A 00` before `9F`, so an un-stored consumption adjustment is dropped when diagnosis ends **[inferred]**.

## Coding

`MS430DS0` has **no coding jobs** (no `CODIERDATEN_*` / `CODIERUNG_*`), and the local NCSEXPER and E46 v74 `daten` coding files have no DME (MS43) module. Vehicle options are set in the calibration (or learned over CAN). They can be read with `ECU_CONFIG` / `ABGAS_VARIANTE_LESEN` (`0B 94`) and the learned part reset with `ADAPT_VARIANTEN_LOESCHEN`. `STATUS_CODIER_CHECKSUMME` (`12 04 0A`) returns a single checksum value. Calibration changes are flashed, see [Flashing](/communication/flashing).

## Security access (`SEED_KEY`)

`SEED_KEY` sends `12 08 90 42 4D 57 <Z>`. `Z` (result `Z_ZAHL`) is a random index the job derives from the clock and folds into a small range. The job retries while the ECU answers `0xA1` and submits the 4-byte key with `12 08 90 k0 k1 k2 k3`. The key derivation, as nfsx implements it, is on the [Flashing](/communication/flashing#_2-security-access) page. Jobs that need security access (`KW_GEBER_FEHLER_RUECKSETZEN`, programming) run it first.

## Job table

All 230 jobs, in SGBD order within each group. **Request** shows the telegram(s) the job sends, without XOR. `xx` = filled from an argument or at run time. A job that takes arguments may overwrite trailing `00` template bytes, which then still show as `00`. Status jobs often also send `12 04 00` first; it's listed when the SGBD does that. ¹ = job name appears in the INPA script `ms430.ipo` (string match, so heuristic).

<!-- GEN:jobs -->
