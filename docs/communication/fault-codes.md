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

| Code | Hex | BMW text (SGBD) | English | Fault types, bits 0–3 (set) | Environment conditions (UW 1–4) |
|---|---|---|---|---|---|
| 001 | `01` | Zuendung Zyl. 2 | Ignition, cylinder 2 | 0: KS Signalleitung -->UBatt; 1: Funkenbrenndauer zu klein; 2: kein Zuendfunke | `N_32`, `MAF`, `V_DUR_IGC_2 HIGH`, `V_DUR_IGC_2 LOW` |
| 002 | `02` | Zuendung Zyl. 4 | Ignition, cylinder 4 | 0: KS Signalleitung -->UBatt; 1: Funkenbrenndauer zu klein; 2: kein Zuendfunke | `N_32`, `MAF`, `V_DUR_IGC_4 HIGH`, `V_DUR_IGC_4 LOW` |
| 003 | `03` | Zuendung Zyl. 6 | Ignition, cylinder 6 | 0: KS Signalleitung -->UBatt; 1: Funkenbrenndauer zu klein; 2: kein Zuendfunke | `N_32`, `MAF`, `V_DUR_IGC_6 HIGH`, `V_DUR_IGC_6 LOW` |
| 005 | `05` | Einspritzventil Zylinder 2 | Injector, cylinder 2 | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `VB`, `LAM_1` |
| 006 | `06` | Einspritzventil Zylinder 1 | Injector, cylinder 1 | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `VB`, `LAM_1` |
| 008 | `08` | Luftmassenmesser | Mass air flow sensor | 0: KS--> UBatt; 1: KS--> Masse o. Unterbrechung | `N_32`, `THR`, `ISAPWM_ISA`, `VMAF` |
| 010 | `0A` | TKW | Coolant temperature (TKW) | 0: KS--> UBatt o. Unterbr.; 1: KS--> Masse | `N_32`, `MAF`, `TIA`, `TCO (Fehlerwert)` |
| 011 | `0B` | Kuehlerausgangstemperatur | Radiator outlet temperature | 0: KS--> UBatt o. Unterbr.; 1: KS--> Masse | `N_32`, `MAF`, `TIA`, `TCO_EX (Fehlerwert)` |
| 012 | `0C` | TKW-MAX Plausibilitaet | Coolant temperature maximum plausibility | 0: TKW_MAX-Plausibilitaet | `TIA`, `TCO`, `TCO_ST`, `TCO_STOP` |
| 013 | `0D` | Plausibilitaet Kuehlerauslasstemperatur | Radiator outlet temperature plausibility | 0: Kuehlerauslasstemperatursensorsignal zu hoch nach Start; 3: Kuehlerauslasstemperatursensorsignal unplausibel | `TCO_EX_START`, `TCO_EX_PLAUS_LOW`, `TCO_EX_DIF_PLAUS`, `TCO_EX_PLAUS_HIGH` |
| 014 | `0E` | TAL | Intake air temperature (TAL) | 0: KS--> UBatt o. Unterbr.; 1: KS--> Masse | `N_32`, `MAF`, `TCO`, `TIA (Fehlerwert)` |
| 015 | `0F` | Plausibilitaet Abstellzeit | Engine-off time plausibility | 1: KS--> Masse; 2: Abstellzeit ueber CAN-Bus unplausibel; 3: Abstellzeit unplausibel | `TCO`, `TCO_ST`, `TCO_STOP`, `T_ES` |
| 016 | `10` | Plausibilitaet Ansauglufttemperatur | Intake air temperature plausibility | 0: Max-Fehler; 1: Min-Fehler; 3: Ansauglufttemperatursensorsignal unplausibel | `TIA_PLAUS_MAX_DIAG`, `TIA_PLAUS_MIN_DIAG`, `TIA_DIF_DIAG`, `TIA` |
| 017 | `11` | Plausibilitaet Motorkuehlwassertemperatur | Engine coolant temperature plausibility | 1: KS--> Masse; 3: Motortemperatursensor konstant | `TCO_ST`, `TCO_RAW`, `TCO_DIF_DIAG`, `TCO_SUB_DIF_DIAG` |
| 018 | `12` | NW_A - Fehler | Exhaust camshaft sensor | 2: kein Signal; 3: Signal nicht plausibel | `N_32`, `Motorbetriebszustand`, `TOIL`, `VB` |
| 019 | `13` | VANOS-Magnetventil Auslass-NW | VANOS solenoid valve, exhaust camshaft | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `VB`, `Motorbetriebszustand`, `TOIL`, `TIA` |
| 021 | `15` | VANOS-Magnetventil Einlass-NW | VANOS solenoid valve, intake camshaft | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `VB`, `Motorbetriebszustand`, `TOIL`, `TIA` |
| 022 | `16` | Einspritzventil Zylinder 3 | Injector, cylinder 3 | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `VB`, `LAM_1` |
| 023 | `17` | Einspritzventil Zylinder 6 | Injector, cylinder 6 | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `VB`, `LAM_2` |
| 024 | `18` | Einspritzventil Zylinder 4 | Injector, cylinder 4 | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `VB`, `LAM_2` |
| 025 | `19` | Lambdasondenheizung Bank 1 | Lambda sensor heater, bank 1 | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `VLS_UP_1`, `VB` |
| 027 | `1B` | LLFS schliessende Spule elektrisch | Idle actuator closing coil, electrical | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `MAF_KGH`, `N_32`, `PVS_AV`, `ISAPWM` |
| 029 | `1D` | Zuendung Zyl. 1 | Ignition, cylinder 1 | 0: KS Signalleitung -->UBatt; 1: Funkenbrenndauer zu klein; 2: kein Zuendfunke | `N_32`, `MAF`, `V_DUR_IGC_1 HIGH`, `V_DUR_IGC_1 LOW` |
| 030 | `1E` | Zuendung Zyl. 3 | Ignition, cylinder 3 | 0: KS Signalleitung -->UBatt; 1: Funkenbrenndauer zu klein; 2: kein Zuendfunke | `N_32`, `MAF`, `V_DUR_IGC_3 HIGH`, `V_DUR_IGC_3 LOW` |
| 031 | `1F` | Zuendung Zyl. 5 | Ignition, cylinder 5 | 0: KS Signalleitung -->UBatt; 1: Funkenbrenndauer zu klein; 2: kein Zuendfunke | `N_32`, `MAF`, `V_DUR_IGC_5 HIGH`, `V_DUR_IGC_5 LOW` |
| 033 | `21` | Einspritzventil Zylinder 5 | Injector, cylinder 5 | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `VB`, `LAM_2` |
| 035 | `23` | Relais Sekundaerluftpumpe | Secondary air pump relay | 0: KS--> UB; 1: KS--> Masse o. Unterb. | `N_32`, `TCO`, `TIA`, `VB` |
| 036 | `24` | Hauptrelais | Main relay | 0: Hauptrelais nicht in Ordnung | `VB`, `V_IGK`, `TCO`, `N_32` |
| 037 | `25` | Schaltverzoegerung Hauptrelais | Main relay switching delay | 0: Hauptrelais schaltet nicht / verzoegert | `VB`, `V_IGK`, `TCO`, `N_32` |
| 038 | `26` | Kupplungsschalter defekt | Clutch switch defective | 0: Kupplungsschalter defekt | `N_32`, `TCO`, `TIA`, `VB` |
| 039 | `27` | BLS-BTS-Plausibilisierung | Brake light / brake test switch plausibility | 0: BLS defekt oder BTS klemmt aktiv; 1: BTS defekt | `N_32`, `TIA`, `TCO`, `VB` |
| 042 | `2A` | MFL-redundante Codierung des Signals | MFL (steering wheel buttons) redundant signal coding | 3: Signal unplausibel | `N_32`, `VB`, `VS`, `TCO` |
| 043 | `2B` | MFL-Wipptaster | MFL rocker switch | 3: Wipptaster defekt | `N_32`, `VB`, `VS`, `TCO` |
| 045 | `2D` | MFL-Toggle-Bit | MFL toggle bit | 3: Toggle-Bit-Periode falsch | `N_32`, `VB`, `VS`, `TCO` |
| 047 | `2F` | Momentenbegrenzung Sicherheitskonzept Ebene1 | Torque limitation, safety concept level 1 | 0: Motormoment unplausibel zu Fahrerwunsch | `N_32`, `TCO`, `TQI_LIM_MAX`, `TQI_TPS_AV_COR` |
| 048 | `30` | Monitoring Steuergeraete Selbsttest 1 | Monitoring: ECU self-test 1 | 3: Steuergeraet defekt | `Monitoring ERR_CONV_MON`, `V_PVS_2_MC`, `V_PVS_2_MU`, `VB` |
| 049 | `31` | Monitoring ERR_TQI_AV_MON | Monitoring: ERR_TQI_AV_MON | 3: Momentenueberwachung, Regelgrenze ueberschritten | `N_32_MON`, `TQI_SP_MON`, `TQI_AV_MON`, `PVS_AV_MON` |
| 050 | `32` | Monitoring ERR_TQI_N_MAX_MON | Monitoring: ERR_TQI_N_MAX_MON | 3: Steuergeraet defekt | `N_32_MON`, `STATE_IV`, `PVS_AV_MON`, `ECU_STATE` |
| 051 | `33` | Monitoring ERR_TQI_N_MAX_NVMY_MON | Monitoring: ERR_TQI_N_MAX_NVMY_MON | 0: Applikationsdaten pruefen | `ERR_CODE_MU_MU`, `ERR_COD_1_MC_MU`, `N_MAX_MON_LB`, `N_MAX_MON_HB` |
| 052 | `34` | Abgasklappe | Exhaust flap | 0: KS--> UB; 1: KS--> Masse o. Unterbr. | `N_32`, `MAF`, `TCO`, `VB` |
| 053 | `35` | LLFS oeffnende Spule elektrisch | Idle actuator opening coil, electrical | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `MAF_KGH`, `N_32`, `PVS_AV`, `ISAPWM` |
| 055 | `37` | Lambdasondenheizung Bank 2 | Lambda sensor heater, bank 2 | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `VLS_UP_2`, `VB` |
| 056 | `38` | ZSR Messwiderstand | Ignition-current measuring resistor (ZSR) | 2: Unterbrechung Messwiderstand | `N_32`, `MAF`, `TCO`, `VB` |
| 057 | `39` | Klopfsensor 1 | Knock sensor 1 | 1: Geraeuschwert zu gering | `N_32`, `MAF`, `KNK_PWM`, `NL_5` |
| 058 | `3A` | Monitoring Steuergeraete Selbsttest 2 | Monitoring: ECU self-test 2 | 3: Steuergeraet defekt | `Monitoring ERR_N_32_MON`, `N_32_MON`, `IF_T_SEG_MIS`, `ECU_STATE` |
| 059 | `3B` | Klopfsensor 2 | Knock sensor 2 | 1: Geraeuschwert zu gering | `N_32`, `MAF`, `KNK_PWM`, `NL_2` |
| 061 | `3D` | Lambdasondenheizung nach Kat Bank 2 | Lambda sensor heater after cat, bank 2 | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `VLS_DOWN_2`, `VB` |
| 062 | `3E` | Sekundaerluftventil | Secondary air valve | 0: KS--> UB; 1: KS--> Masse o. Unterb. | `N_32`, `TCO`, `TIA`, `VB` |
| 063 | `3F` | Signal CAN Umgebungstemperatur | CAN signal, ambient temperature | 2: Umgebungstemperatur ueber CAN-Bus unplausibel | `N_32`, `TAM`, `T_AST`, `Motorbetriebszustand` |
| 064 | `40` | Plausibilitaet Umgebungstemperatur | Ambient temperature plausibility | 3: Umgebungstemperatur unplausibel | `TAM_DIF_PLAUS`, `TAM_DIF_DIAG`, `T_AST`, `Motorbetriebszustand` |
| 065 | `41` | NW_E- Fehler | Intake camshaft sensor | 2: kein Signal; 3: Signal nicht plausibel | `N_32`, `Motorbetriebszustand`, `TOIL`, `VB` |
| 066 | `42` | Monitoring Steuergeraete Selbsttest 4 | Monitoring: ECU self-test 4 | 3: Steuergeraet defekt | `Monitoring ERR_TPS_MON`, `TPS_AV`, `V_TPS_1_MON`, `V_TPS_2_MON` |
| 067 | `43` | Monitoring Steuergeraete Selbsttest 5 | Monitoring: ECU self-test 5 | 3: Steuergeraet defekt | `Monitoring ERR_MAF_MON`, `V_PVS_2_MU`, `V_TPS_2_MON`, `MAF_MON` |
| 068 | `44` | Tankentlueftungsventil | Tank vent (purge) valve | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `TCO`, `CPPWM` |
| 069 | `45` | Kraftstoffpumpenrelais | Fuel pump relay | 0: KS--> UB; 1: KS--> Masse o. Unterbr. | `N_32`, `VS`, `TCO`, `VB` |
| 070 | `46` | Monitoring Steuergeraete Selbsttest 6 | Monitoring: ECU self-test 6 | 3: Steuergeraet defekt | `Monitoring ERR_MSR_INH_MON`, `TQI_MSR_MON`, `T_MSR_INH_MON`, `VB` |
| 071 | `47` | Monitoring Steuergeraete Selbsttest 7 | Monitoring: ECU self-test 7 | 3: Steuergeraet defekt | `Monitoring ERR_CRU_INH_MON`, `VS_FIL`, `T_CRU_INH_MON`, `LV_BRAKE_MON` |
| 074 | `4A` | Relais Klimakompressor | A/C compressor relay | 0: KS--> UB; 1: KS--> Masse o. Unterbr. | `N_32`, `VS`, `TCO`, `VB` |
| 079 | `4F` | Lambdasondenheizung nach Kat Bank 1 | Lambda sensor heater after cat, bank 1 | 0: KS--> UB; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `VLS_DOWN_1`, `VB` |
| 083 | `53` | KW - Fehler | Crankshaft sensor | 2: kein Signal; 3: Signal nicht plausibel | `N_32`, `Motorbetriebszustand`, `TOIL`, `VB` |
| 090 | `5A` | TEG_UP_1 | TEG_UP_1 (SGBD-internal name) | 0: KS-->VB; 1: KS-->Masse | `N_32`, `MAF`, `TCO`, `V_TEG` |
| 091 | `5B` | TEG_UP_2 | TEG_UP_2 (SGBD-internal name) | 0: KS-->VB; 1: KS-->Masse | `N_32`, `MAF`, `TCO`, `V_TEG` |
| 092 | `5C` | TEG_DOWN_1 | TEG_DOWN_1 (SGBD-internal name) | 0: KS-->VB; 1: KS-->Masse | `N_32`, `MAF`, `TCO`, `V_TEG` |
| 093 | `5D` | TEG_DOWN_2 | TEG_DOWN_2 (SGBD-internal name) | 0: KS-->VB; 1: KS-->Masse | `N_32`, `MAF`, `TCO`, `V_TEG` |
| 094 | `5E` | Fehler Sekundaerluftmassenmesser | Secondary air mass flow sensor fault | 3: Fehler Sekundaerluftmassenmesser | `TCO_ST`, `TIA_ST`, `N_32`, `MAF` |
| 095 | `5F` | SAV oder SA-Schlauch blockiert | Secondary air valve or hose blocked | 3: SAV oder SA-Schlauch blockiert | `TCO_ST`, `TIA_ST`, `N_32`, `MAF` |
| 096 | `60` | Sekundaerluftpumpe nicht aktiv | Secondary air pump not active | 3: Sekundaerluftpumpe nicht aktiv | `TCO_ST`, `TIA_ST`, `N_32`, `MAF` |
| 097 | `61` | SA-Durchsatz zu gering | Secondary air flow too low | 3: SA-Durchsatz zu gering | `TCO_ST`, `TIA_ST`, `N_32`, `MAF` |
| 098 | `62` | SA-Durchsatz zu gross | Secondary air flow too high | 3: SA-Durchsatz zu gross | `TCO_ST`, `TIA_ST`, `N_32`, `MAF` |
| 099 | `63` | Sekundaerluftventil klemmt offen | Secondary air valve stuck open | 3: Sekundaerluftventil klemmt offen | `TCO_ST`, `TIA_ST`, `N_32`, `MAF` |
| 100 | `64` | Steuergeraetefehler | ECU fault | 3: Signal nicht plausibel | `TCO`, `VB`, `Stg-Fehler Low-Byte`, `Stg-Fehler High-Byte` |
| 103 | `67` | Regelvanos mechanisch Einlass | VANOS intake, mechanical | 3: Adapt.wert ausserhalb Toleranz | `CAM_AV_IN_RAW`, `CAM_REF_IN`, `N_32`, `TOIL` |
| 104 | `68` | Regelvanos mechanisch Auslass | VANOS exhaust, mechanical | 3: Adapt.wert ausserhalb Toleranz | `CAM_AV_EX_RAW`, `CAM_REF_EX`, `N_32`, `TOIL` |
| 105 | `69` | Regelvanos mech. Einlass schwergaengig oder blockiert | VANOS intake sluggish or blocked | 3: VANOS blockiert/schwergaengig | `N_32`, `TOIL`, `CAM_AV_IN`, `CAM_SP_IN` |
| 106 | `6A` | Regelvanos mech. Auslass schwergaengig oder blockiert | VANOS exhaust sluggish or blocked | 3: VANOS blockiert/schwergaengig | `N_32`, `TOIL`, `CAM_AV_EX`, `CAM_SP_EX` |
| 109 | `6D` | Endstufen-Fehler | Output stage fault | 0: MTC-Endstufe | `TPS_AV`, `TPS_SP`, `TIA`, `VB` |
| 110 | `6E` | Pedalwertsensor 1 | Pedal position sensor 1 | 0: KS-->VB; 1: KS-->Masse o. Leitungsbruch | `V_PVS_1`, `V_PVS_2`, `V_REF_1`, `V_REF_2` |
| 111 | `6F` | Pedalwertsensor 2 | Pedal position sensor 2 | 0: KS-->VB; 1: KS-->Masse o. Leitungsbruch | `V_PVS_1`, `V_PVS_2`, `V_REF_1`, `V_REF_2` |
| 112 | `70` | Drosselklappensensor 1 | Throttle position sensor 1 | 0: KS-->VB oder LB; 1: KS-->Masse | `V_TPS_1`, `V_TPS_2`, `V_REF_1`, `V_REF_2` |
| 113 | `71` | Drosselklappensensor 2 | Throttle position sensor 2 | 0: KS gegen UB; 1: KS nach Masse oder LB | `V_TPS_1`, `V_TPS_2`, `V_REF_1`, `V_REF_2` |
| 114 | `72` | PVS-Plausibilitaet | Pedal sensor (PVS) plausibility | 3: PVS-Doppelfehler | `VB`, `V_REF_1`, `V_REF_2`, `TIA` |
| 115 | `73` | TPS-Adaption | Throttle (TPS) adaptation | 0: Adaptionsbedingungen verletzt; 1: Spg.-Werte bei LIH-Adaption nicht zul.; 2: Federtest und LIH-Check nicht bestanden; 3: Spg.-Werte bei UMA-Adaption nicht zul. | `V_TPS_1`, `V_TPS_2`, `VB`, `TIA` |
| 117 | `75` | PVS_RATIO | Pedal sensor ratio (PVS_RATIO) | 3: PVS-Spannung unplausibel | `V_PVS_1`, `V_PVS_2`, `V_REF_1`, `V_REF_2` |
| 118 | `76` | TPS-MAF Unplausibilitaet | Throttle vs. air mass implausible | 3: TPS-Poti 1 unplausibel zur Luftmasse | `V_TPS_1`, `V_TPS_2`, `MAF`, `TPS_MAF_DIF_1` |
| 119 | `77` | TPS-MAF Unplausibilitaet | Throttle vs. air mass implausible | 3: TPS-Poti 2 unplausibel zur Luftmasse | `V_TPS_1`, `V_TPS_2`, `MAF`, `TPS_MAF_DIF_2` |
| 120 | `78` | Unplausibilitaet Gas + Bremse | Accelerator + brake implausible | 0: gleichzeitige Betaetigung Gas + Bremse | `PVS_AV`, `TPS_AV`, `ISAPWM`, `N_32` |
| 122 | `7A` | Temperaturfuehler Oel | Oil temperature sensor | 0: KS--> UB o. Unterbr.; 1: KS--> Masse | `N_32`, `MAF`, `TCO`, `TOIL` |
| 123 | `7B` | Thermostatheizung, KFK | Thermostat heater (map cooling, KFK) | 0: KS--> UB; 1: KS--> Masse o. Unterbr. | `N_32`, `MAF`, `TCO`, `VB` |
| 124 | `7C` | Variable Sauganlage | Variable intake manifold (DISA) | 0: KS--> UB; 1: KS--> Masse o. Unterbr. | `N_32`, `MAF`, `TCO`, `VB` |
| 125 | `7D` | E-Luefter | Electric fan | 0: KS-->VB/Masse o. Leitungsbruch | `N_32`, `MAF`, `TCO`, `VB` |
| 126 | `7E` | Endstufenfehler DMTL-Ventil | Output stage, DMTL valve | 0: KS--> VB; 1: KS--> Masse o. Unterb. | `N_32`, `VB`, `TAM`, `VS` |
| 128 | `80` | EWS-Uebertragung/-Parity | EWS transmission / parity | 2: Timeout abgelaufen; 3: Uebertragung-/Parity-Fehler | `VS`, `VB`, `TCO`, `N_32` |
| 129 | `81` | Timeout SSG - Botschaft | Timeout, SSG (SMG) message | 3: Timeoutzeit erreicht | `N_32`, `MAF`, `TCO`, `VB` |
| 130 | `82` | Timeout CAN-Botschaft ASC1 | Timeout, CAN message ASC1 | 3: Timeoutzeit erreicht | `N_32`, `MAF`, `TCO`, `VB` |
| 131 | `83` | Timeout CAN-Botschaft INSTR2 | Timeout, CAN message INSTR2 | 3: Timeoutzeit erreicht | `N_32`, `MAF`, `TCO`, `VB` |
| 132 | `84` | Timeout CAN-Botschaft INSTR3 | Timeout, CAN message INSTR3 | 3: Timeoutzeit erreicht | `N_32`, `MAF`, `TCO`, `VB` |
| 133 | `85` | Timeout CAN-Botschaft ASC3 | Timeout, CAN message ASC3 | 3: Timeoutzeit erreicht | `N_32`, `MAF`, `TCO`, `VB` |
| 134 | `86` | SSG-Eingriff unplausibel | SSG (SMG) intervention implausible | 0: SSG-Eingriff unplausibel; 1: SSG-Moment unplausibel; 2: Timeout Message Counter | `STATE_ERR_AMT`, `TQI_AMT`, `TQI`, `STATE_AMT` |
| 135 | `87` | TPS-Startpruefung | Throttle start check | 0: Neuadaption erforderlich | `V_TPS_1`, `V_TPS_2`, `TIA`, `VB` |
| 136 | `88` | TPS-Startpruefung | Throttle start check | 0: Federtest/LIH-check nicht bestanden | `V_TPS_1`, `V_TPS_2`, `TIA`, `VB` |
| 137 | `89` | Timeout CAN-Botschaft LWS1 | Timeout, CAN message LWS1 (steering angle) | 3: Timeoutzeit erreicht | `N_32`, `MAF`, `TCO`, `VB` |
| 139 | `8B` | Signal CAN Tankfuellstand | CAN signal, fuel level | 3: Tankfuellstand ueber CAN-Bus unplausibel | `Motorbetriebszustand`, `FTL`, `FTL_LE`, `FTL_RI` |
| 140 | `8C` | Endstufenfehler DMTL-Pumpe | Output stage, DMTL pump | 0: KS--> VB; 1: KS--> Masse o. Unterb. | `N_32`, `VB`, `TAM`, `VS` |
| 141 | `8D` | Plausibilitaet Tankfuellstand | Fuel level plausibility | 1: KS--> Masse o. Unterb.; 3: Tankfuellstand unplausibel | `Motorbetriebszustand`, `FTL`, `T_AST`, `VB` |
| 142 | `8E` | Modulfehler DMTL | DMTL module fault | 0: Max-Fehler; 1: Min-Fehler; 2: Plausibilitaetsfehler; 3: Signalfehler | `CUR_DMTL_REF_LEAK`, `FTL`, `T_ACT_LEAK_MES`, `CUR_DMTL_DIF_REF_ROUGH_LEAK` |
| 143 | `8F` | Tankleckdiagnose mit DMTL | Tank leak diagnosis (DMTL) | 0: Grobleck; 1: Kleinstleck | `CUR_DMTL_REF_LEAK`, `FTL`, `CUR_DMTL_ROUGH_LEAK_MIN`, `CUR_DMTL_COR_FIL` |
| 146 | `92` | VCC-Poti 1 | Sensor supply (VCC) 1 | 3: Spannungsregler PVS-Potis fehlerhaft | `TPS_AV_1`, `PVS_AV_1`, `V_REF_1`, `V_REF_2` |
| 147 | `93` | VCC-Poti 2 | Sensor supply (VCC) 2 | 3: Spannungsregler PVS-Potis fehlerhaft | `TPS_AV_2`, `PVS_AV_2`, `V_REF_1`, `V_REF_2` |
| 149 | `95` | LM_HFM | Air mass (LM_HFM) | 0: Plausibilitaetsfehler LM / MDK_IST | `TPS_AV_1`, `TPS_AV_2`, `MAF`, `N_32` |
| 150 | `96` | Lambdasondenspannung Vor-KAT-Sonde 1 | Lambda sensor voltage, pre-cat sensor 1 | 0: KS--> UBatt; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `R_LS_UP_1`, `VLS_UP_1` |
| 151 | `97` | Lambdasondenspannung Vor-KAT-Sonde 2 | Lambda sensor voltage, pre-cat sensor 2 | 0: KS--> UBatt; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `R_LS_UP_2`, `VLS_UP_2` |
| 152 | `98` | Lambdasondenspannung Nach-KAT-Sonde 1 | Lambda sensor voltage, post-cat sensor 1 | 0: KS--> UBatt; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `R_LS_DOWN_1`, `VLS_DOWN_1` |
| 153 | `99` | Lambdasondenspannung Nach-KAT-Sonde 2 | Lambda sensor voltage, post-cat sensor 2 | 0: KS--> UBatt; 1: KS--> Masse; 2: Unterbrechung | `N_32`, `MAF`, `R_LS_DOWN_2`, `VLS_DOWN_2` |
| 160 | `A0` | MTC-Lageregler PI-Summenpruefung | Throttle (MTC) position controller, PI sum check | 0: Tastverhaeltnis &lt; 1s ueberschritten | `TPS_AV`, `TPS_SP`, `MTCPWM`, `VB` |
| 161 | `A1` | MTC-Lageregler PI-Summenpruefung | Throttle (MTC) position controller, PI sum check | 0: Tastverhaeltnis > 1s ueberschritten | `TPS_AV`, `TPS_SP`, `MTCPWM`, `VB` |
| 162 | `A2` | MTC-Lageregler Regeldifferenz | Throttle (MTC) position controller, control deviation | 0: Regeldifferenzpruefung | `TPS_AV`, `TPS_SP`, `MTCPWM`, `VB` |
| 168 | `A8` | Thermostat klemmt offen | Thermostat stuck open | 0: Thermostat klemmt offen | `N_32`, `MAF`, `TCO_EX`, `TCO` |
| 186 | `BA` | LS1-Betriebsbereitschaft waehrend aktivem LR | Lambda sensor 1 readiness during closed loop | 0: Sonde nicht mehr betriebswarm | `TCO`, `VB`, `VLS_MMV_MIN_UP_1`, `VLS_MMV_MAX_UP_1` |
| 187 | `BB` | LS2-Betriebsbereitschaft waehrend aktivem LR | Lambda sensor 2 readiness during closed loop | 0: Sonde nicht mehr betriebswarm | `TCO`, `VB`, `VLS_MMV_MIN_UP_2`, `VLS_MMV_MAX_UP_2` |
| 188 | `BC` | Lambdasondenheizung Vor-KAT-Sonde 1 | Lambda heater, pre-cat sensor 1 | 3: Sondenheizung defekt | `N_32`, `MAF`, `VLS_UP_1`, `R_MV_LS_DIAG_UP_1` |
| 189 | `BD` | Lambdasondenheizung Vor-KAT-Sonde 2 | Lambda heater, pre-cat sensor 2 | 3: Sondenheizung defekt | `N_32`, `MAF`, `V_LS_UP_2`, `R_MV_LS_DIAG_UP_2` |
| 190 | `BE` | Lambdasondenheizung Nach-KAT-Sonde 1 | Lambda heater, post-cat sensor 1 | 3: Sondenheizung defekt | `N_32`, `MAF`, `VLS_DOWN_1`, `R_MV_LS_DIAG_DOWN_1` |
| 191 | `BF` | Lambdasondenheizung Nach-KAT-Sonde 2 | Lambda heater, post-cat sensor 2 | 3: Sondenheizung defekt | `N_32`, `MAF`, `V_LS_DOWN_2`, `R_MV_LS_DIAG_DOWN_2` |
| 196 | `C4` | Fehler Variante Drucksensor erkennen | Pressure sensor variant detection | 0: Wert im Bootbereich unplausibel; 1: Fehlerwert im Bootbereich abgelegt; 2: Lernen fehlgeschlagen | `Drucksensor lernen Zaehler`, `Drucksensor Variante lernen`, `Drucksensor lernen 1=aktiv 2=Fehler`, `Drucksensor 10=KP120 5=Motorola 0=unbekannt` |
| 197 | `C5` | Umgebungsdrucksensor | Ambient pressure sensor | 0: KS-->VB oder Leitungsbruch; 1: KS-->Masse | `N_32`, `MAF`, `CPPWM`, `V_AMP_ERR` |
| 198 | `C6` | Kat-Wirkungsgrad bei Anspringzeit Bk1 | Cat efficiency at light-off, bank 1 | 0: Kat-Wirkungsgrad bei Anspringzeit | `N_32`, `MAF`, `TCO`, `TIA` |
| 199 | `C7` | Kat-Wirkungsgrad bei Anspringzeit Bk2 | Cat efficiency at light-off, bank 2 | 0: Kat-Wirkungsgrad bei Anspringzeit | `N_32`, `MAF`, `TCO`, `TIA` |
| 202 | `CA` | Lambdaregelgrenze Bank1 | Lambda control limit, bank 1 | 0: Gemischgrenze fett; 1: Gemischgrenze mager; 3: FUS aktiv bei Fehlereintrag | `N_32`, `TCO`, `R_LS_UP_1`, `VLS_UP_1` |
| 203 | `CB` | Lambdaregelgrenze Bank2 | Lambda control limit, bank 2 | 0: Gemischgrenze fett; 1: Gemischgrenze mager; 3: FUS aktiv bei Fehlereintrag | `N_32`, `TCO`, `R_LS_UP_2`, `VLS_UP_2` |
| 204 | `CC` | Leerlaufdrehzahl | Idle speed | 3: LL-Drehzahl Abweichung | `N_32`, `THR`, `ISAPWM`, `MAF` |
| 209 | `D1` | EWS-Code | EWS code | 1: Startwert nicht akzeptiert/Zufallszahl nicht geaendert; 2: Zufallszahl hat nicht weitergeschaltet; 3: EWS-Code unplausibel | `VS`, `VB`, `TCO`, `N_32` |
| 210 | `D2` | ZSR Fehler (>2 Zyl.) | ZSR fault (> 2 cylinders) | 3: ZSR Fehler (>2 Zyl.) | `N_32`, `MAF`, `TCO`, `VB` |
| 211 | `D3` | LLFS Fehler in der Mechanik | Idle actuator mechanical fault | 0: LLFS klemmt offen; 1: LLFS klemmt geschlossen | `MAF_KGH`, `N_32`, `PVS_AV`, `ISAPWM` |
| 214 | `D6` | Tachosignal unplausibel | Speed signal implausible | 3: Signale nicht plausibel | `N_32`, `MAF`, `GEAR_SEL_DISP`, `VB` |
| 215 | `D7` | Nach-Kat-Sonde, Aktivitaetsueberpruefung BK1 (Sonde 3) | Post-cat sensor activity check, bank 1 (sensor 3) | 0: Magerspannung nicht erreicht; 1: Fettspannung nicht erreicht | `VLS_DOWN_1`, `VLS_DOWN_2`, `MAF`, `N_32` |
| 216 | `D8` | Nach-Kat-Sonde, Aktivitaetsueberpruefung BK2 (Sonde 4) | Post-cat sensor activity check, bank 2 (sensor 4) | 0: Magerspannung nicht erreicht; 1: Fettspannung nicht erreicht | `VLS_DOWN_1`, `VLS_DOWN_2`, `MAF`, `N_32` |
| 217 | `D9` | Timeout CAN-Botschaft EGS1 | Timeout, CAN message EGS1 | 3: Timeoutzeit erreicht | `N_32`, `MAF`, `TCO`, `VB` |
| 219 | `DB` | CAN bus_off | CAN bus off | 3: CAN bus_off | `N_32`, `MAF`, `TCO`, `VB` |
| 220 | `DC` | NKAT-Sondenspannung, Sonde zu langsam BK1 | Post-cat sensor too slow, bank 1 | 1: Sonde zu langsam | `N_32`, `MAF`, `TCO`, `VLS_DOWN_1_PREV_DIAG` |
| 221 | `DD` | NKAT-Sondenspannung, Sonde zu langsam BK2 | Post-cat sensor too slow, bank 2 | 1: Sonde zu langsam | `N_32`, `MAF`, `TCO`, `VLS_DOWN_2_PREV_DIAG` |
| 222 | `DE` | Lambdaregelung nach vorgegebener Zeit nicht aktiv | Lambda control not active after set time | 0: TCO unplausibel | `N_32`, `MAF`, `TCO_ST`, `TCO` |
| 223 | `DF` | Sprungzeit NKAT-Sonde BK1 | Post-cat sensor transition time, bank 1 | 0: Sprungzeit zu gross | `N_32`, `MAF`, `TCO`, `VLS_CAT_CYCNR_1` |
| 224 | `E0` | Sprungzeit NKAT-Sonde BK2 | Post-cat sensor transition time, bank 2 | 0: Sprungzeit zu gross | `N_32`, `MAF`, `TCO`, `VLS_CAT_CYCNR_2` |
| 225 | `E1` | Sprungzeit NKAT-Sonde BK2 | Post-cat sensor transition time, bank 2 (duplicate text in SGBD) | 0: im Magerbereich zu gross; 1: im Fettbereich zu gross | `VLS_MMV_MIN_UP_1`, `VLS_MMV_MAX_UP_1`, `CAT_DIAG_1`, `VLS_CYC_AFL_RATIO_MV_1` |
| 226 | `E2` | Lambdatrimmregelung Nach-Kat-Bank 2 | Lambda trim control, post-cat bank 2 | 0: im Magerbereich zu gross; 1: Im Fettbereich zu gross | `VLS_MMV_MIN_UP_2`, `VLS_MMV_MAX_UP_2`, `CAT_DIAG_2`, `VLS_CYC_AFL_RATIO_MV_2` |
| 227 | `E3` | Lambdareglerabweichung Bank 1 | Lambda control deviation, bank 1 | 0: Abweichung fett; 1: Abweichung mager; 3: FUS aktiv bei Fehlereintrag | `N_32`, `MAF`, `TCO`, `LAM_MV_1` |
| 228 | `E4` | Lambdareglerabweichung Bank 2 | Lambda control deviation, bank 2 | 0: Abweichung fett; 1: Abweichung mager; 3: FUS aktiv bei Fehlereintrag | `N_32`, `MAF`, `TCO`, `LAM_MV_2` |
| 229 | `E5` | Regelfrequenz Lambdasonde Bank 1 | Lambda sensor control frequency, bank 1 | 0: im Magerbereich zu gross; 1: im Fettbereich zu gross; 2: im Mager- u. Fettbereich zu gross | `N_32`, `MAF`, `VLS_MMV_MIN_UP_1`, `LSHPWM_UP_1` |
| 230 | `E6` | Regelfrequenz Lambdasonde Bank 2 | Lambda sensor control frequency, bank 2 | 0: im Magerbereich zu gross; 1: im Fettbereich zu gross; 2: im Mager- u. Fettbereich zu gross | `N_32`, `MAF`, `VLS_MMV_MIN_UP_2`, `LSHPWM_UP_2` |
| 231 | `E7` | Sprungzeit Lambdasonde Bank 1 | Lambda sensor transition time, bank 1 | 1: zu gross; 2: von fett nach mager zu gross; 3: von mager nach fett zu gross | `N_32`, `MAF`, `VLS_MMV_MIN_UP_1`, `LSHPWM_UP_1` |
| 232 | `E8` | Sprungzeit Lambdasonde Bank 2 | Lambda sensor transition time, bank 2 | 1: zu gross; 2: von fett nach mager zu gross; 3: von mager nach fett zu gross | `N_32`, `MAF`, `VLS_MMV_MIN_UP_2`, `LSHPWM_UP_2` |
| 233 | `E9` | Katalysatorwirkungsgrad Hauptkatalysator Bank 1 | Main catalyst efficiency, bank 1 | 0: Katalysatorwirkungsgrad zu klein | `N_32`, `MAF`, `TCO`, `TIA` |
| 234 | `EA` | Katalysatorwirkungsgrad Hauptkatalysator Bank 2 | Main catalyst efficiency, bank 2 | 0: Katalysatorwirkungsgrad zu klein | `N_32`, `MAF`, `TCO`, `TIA` |
| 235 | `EB` | Lambdatrimmregelung Vor-Kat-Bank 1 | Lambda trim control, pre-cat bank 1 | 0: im Magerbereich zu gross; 1: Im Fettbereich zu gross | `VLS_MMV_MIN_UP_1`, `VLS_MMV_MAX_UP_1`, `CAT_DIAG_1`, `VLS_CYC_AFL_RATIO_MV_1` |
| 236 | `EC` | Lambdatrimmregelung Vor-Kat-Bank 2 | Lambda trim control, pre-cat bank 2 | 0: Im Magerbereich zu gross; 1: Im Fettbereich zu gross | `VLS_MMV_MIN_UP_2`, `VLS_MMV_MAX_UP_2`, `CAT_DIAG_2`, `VLS_CYC_AFL_RATIO_MV_2` |
| 238 | `EE` | Verbrennungsaussetzer Zylinder 1 | Misfire, cylinder 1 | 0: Misfire CARB_A; 1: Misfire CARB_B1; 2: Misfire CARB_B4; 3: FUS aktiv bei Fehlereintrag | `TCO`, `N_32_TOL`, `MAF_TOL`, `MAF_BOL` |
| 239 | `EF` | Verbrennungsaussetzer Zylinder 2 | Misfire, cylinder 2 | 0: Misfire CARB_A; 1: Misfire CARB_B1; 2: Misfire CARB_B4; 3: FUS aktiv bei Fehlereintrag | `TCO`, `N_32_TOL`, `MAF_TOL`, `MAF_BOL` |
| 240 | `F0` | Verbrennungsaussetzer Zylinder 3 | Misfire, cylinder 3 | 0: Misfire CARB_A; 1: Misfire CARB_B1; 2: Misfire CARB_B4; 3: FUS aktiv bei Fehlereintrag | `TCO`, `N_32_TOL`, `MAF_TOL`, `MAF_BOL` |
| 241 | `F1` | Verbrennungsaussetzer Zylinder 4 | Misfire, cylinder 4 | 0: Misfire CARB_A; 1: Misfire CARB_B1; 2: Misfire CARB_B4; 3: FUS aktiv bei Fehlereintrag | `TCO`, `N_32_TOL`, `MAF_TOL`, `MAF_BOL` |
| 242 | `F2` | Verbrennungsaussetzer Zylinder 5 | Misfire, cylinder 5 | 0: Misfire CARB_A; 1: Misfire CARB_B1; 2: Misfire CARB_B4; 3: FUS aktiv bei Fehlereintrag | `TCO`, `N_32_TOL`, `MAF_TOL`, `MAF_BOL` |
| 243 | `F3` | Verbrennungsaussetzer Zylinder 6 | Misfire, cylinder 6 | 0: Misfire CARB_A; 1: Misfire CARB_B1; 2: Misfire CARB_B4; 3: FUS aktiv bei Fehlereintrag | `TCO`, `N_32_TOL`, `MAF_TOL`, `MAF_BOL` |
| 244 | `F4` | Segmentzeitmessung fehlerhaft | Segment time measurement faulty | 0: KW - Adaption am Anschlag; 1: KW - Zahnfehler | `N_32`, `MAF`, `TCO`, `VB` |
| 245 | `F5` | Sekundaerluftsystem Bank 1 | Secondary air system, bank 1 | 3: SL-Durchsatz zu gering | `TCO_ST`, `TIA_ST`, `N_32`, `VB` |
| 246 | `F6` | Sekundaerluftsystem Bank 2 | Secondary air system, bank 2 | 3: SL-Durchsatz zu gering | `TCO_ST`, `TIA_ST`, `N_32`, `VB` |
| 247 | `F7` | Sekundaerluftventil | Secondary air valve | 3: SLV klemmt offen | `TCO_ST`, `TIA_ST`, `N_32`, `MAF` |
| 248 | `F8` | NKAT-Sonde, Sondesignal nach SA unplausibel BK1 | Post-cat sensor signal implausible after secondary air, bank 1 | 3: Sondensignal nach SA unplausibel | `N_32`, `MAF`, `TCO`, `VLS_DOWN_1_PREV_DIAG` |
| 249 | `F9` | NKAT-Sonde, Sondesignal nach SA unplausibel BK2 | Post-cat sensor signal implausible after secondary air, bank 2 | 3: Sondensignal nach SA unplausibel | `N_32`, `MAF`, `TCO`, `VLS_DOWN_2_PREV_DIAG` |
| 250 | `FA` | Functional Check TEV | Tank vent valve functional check | 3: Functional Check TEV n.i.O. | `N_32`, `MAF`, `TCO`, `CPPWM` |

## Environment conditions (`FUMWELTTEXTE`)

The names are the firmware's variable names (`N_32` engine speed, `TCO` coolant temperature, `MAF` air mass, `VB` battery voltage, `LAM_1` lambda, …).

| ID | Name | Unit | Value |
|---|---|---|---|
| `0X01` | `CAM_AV_EX` | Grad CRK | raw × 0.8456 − 60 |
| `0X02` | `CAM_AV_EX_RAW` | Grad CRK | raw × 0.8456 − 60 |
| `0X03` | `CAM_AV_IN` | Grad CRK | raw × 0.8456 + 60 |
| `0X04` | `CAM_AV_IN_RAW` | Grad CRK | raw × 0.8456 + 60 |
| `0X05` | `CAM_REF_EX` | Grad CRK | raw × 0.8456 − 60 |
| `0X06` | `CAM_REF_IN` | Grad CRK | raw × 0.8456 + 60 |
| `0X07` | `CAM_SP_EX` | Grad CRK | raw × 0.8456 − 60 |
| `0X08` | `CAM_SP_IN` | Grad CRK | raw × 0.8456 + 60 |
| `0X09` | `CAT_DIAG_1` | - | raw × 1.0039 |
| `0X0A` | `CAT_DIAG_2` | - | raw × 1.0039 |
| `0X0B` | `CPPWM` | % | raw × 0.3906 |
| `0X0C` | `CUR_DMTL_COR_FIL` | mA | raw × 1.5686 |
| `0X0D` | `CUR_DMTL_DIF_REF_ROUGH_LEAK` | mA | raw × 1.5686 |
| `0X0E` | `CUR_DMTL_REF_LEAK` | mA | raw × 1.5686 |
| `0X0F` | `CUR_DMTL_ROUGH_LEAK_MIN` | mA | raw × 1.5686 |
| `0X10` | `ERR_CODE_MU_MU` | dez | raw |
| `0X11` | `ERR_COD_1_MC_MU` | dez | raw |
| `0X12` | `FTL` | l | raw |
| `0X13` | `GEAR_SEL_DISP` | - | raw |
| `0X14` | `ISAPWM` | % | raw × 0.3921 |
| `0X15` | `KNK_PWM` | - | raw × 0.0039 |
| `0X16` | `LAM_1` | % | raw × 0.3906 − 50 |
| `0X17` | `LAM_2` | % | raw × 0.3906 − 50 |
| `0X18` | `LAM_MV_1` | % | raw × 0.3906 − 50 |
| `0X19` | `LAM_MV_2` | % | raw × 0.3906 − 50 |
| `0X1A` | `LSHPWM_UP_1` | % | raw × 0.3906 |
| `0X1B` | `LSHPWM_UP_2` | % | raw × 0.3906 |
| `0X1C` | `MAF` | mg/stk | raw × 5.44706 |
| `0X1D` | `MAF_BOL` | mg/stk | raw × 5.44706 |
| `0X1E` | `MAF_KGH` | kg/h | raw × 5.44706 |
| `0X1F` | `MAF_TOL` | mg/stk | raw × 5.44706 |
| `0X20` | `MTCPWM` | % | raw × 0.7874 − 100 |
| `0X21` | `Motorbetriebszustand` | - | raw |
| `0X22` | `NL_2` | V | raw × 0.02 |
| `0X23` | `NL_5` | V | raw × 0.02 |
| `0X24` | `N_32` | rpm | raw × 32 |
| `0X25` | `N_32_TOL` | rpm | raw × 32 |
| `0X26` | `N_MAX_MON_HB` | dez | raw |
| `0X27` | `N_MAX_MON_LB` | dez | raw |
| `0X28` | `PVS_AV` | Grad TPS | raw × 0.4686 |
| `0X29` | `PVS_AV_1` | Grad TPS | raw × 0.4686 |
| `0X2A` | `PVS_AV_2` | Grad TPS | raw × 0.4686 |
| `0X2B` | `R_LS_DOWN_1` | Ohm | raw × 257 |
| `0X2C` | `R_LS_DOWN_2` | Ohm | raw × 257 |
| `0X2D` | `R_LS_UP_1` | Ohm | raw |
| `0X2E` | `R_LS_UP_2` | Ohm | raw |
| `0X2F` | `R_MV_LS_DIAG_DOWN_1` | Ohm | raw × 257 |
| `0X30` | `R_MV_LS_DIAG_DOWN_2` | Ohm | raw × 257 |
| `0X31` | `R_MV_LS_DIAG_UP_1` | Ohm | raw × 257 |
| `0X32` | `R_MV_LS_DIAG_UP_2` | Ohm | raw × 257 |
| `0X33` | `Stg-Fehler High-Byte` | dez | raw |
| `0X34` | `Stg-Fehler Low-Byte` | dez | raw |
| `0X35` | `TAM` | Grad C | raw |
| `0X36` | `TCO` | Grad C | raw × 0.75 − 48 |
| `0X37` | `TCO (Fehlerwert)` | Grad C | raw × 0.7471 − 48 |
| `0X38` | `TCO_EX` | Grad C | raw × 0.7471 − 48 |
| `0X39` | `TCO_EX (Fehlerwert)` | Grad C | raw × 0.7471 − 48 |
| `0X3A` | `TCO_ST` | Grad C | raw × 0.7471 − 48 |
| `0X3B` | `TCO_STOP` | Grad C | raw × 0.7471 − 48 |
| `0X3C` | `THR` | Grad TPS | raw × 0.782 |
| `0X3D` | `TIA` | Grad C | raw × 0.7471 − 48 |
| `0X3E` | `TIA (Fehlerwert)` | Grad C | raw × 0.7471 − 48 |
| `0X3F` | `TIA_ST` | Grad C | raw × 0.7471 − 48 |
| `0X40` | `TOIL` | Grad C | raw × 0.796 − 48 |
| `0X41` | `TPS_AV` | Grad TPS | raw × 1.8968 |
| `0X42` | `TPS_AV_1` | Grad TPS | raw × 1.8968 |
| `0X43` | `TPS_AV_2` | Grad TPS | raw × 1.8968 |
| `0X44` | `TPS_MAF_DIF_1` | mg/stk | raw × 5.44706 |
| `0X45` | `TPS_MAF_DIF_2` | mg/stk | raw × 5.44706 |
| `0X46` | `TPS_SP` | Grad TPS | raw × 1.8968 |
| `0X47` | `TQI_LIM_MAX` | Nm | raw × 4.0118 |
| `0X48` | `TQI_TPS_AV_COR` | Nm | raw × 4.0118 |
| `0X49` | `T_ACT_LEAK_MES` | s | raw × 1.6 |
| `0X4A` | `Monitoring ERR_CONV_MON` | - | raw |
| `0X4B` | `Monitoring ERR_N_32_MON` | - | raw |
| `0X4C` | `Monitoring ERR_PVS_MON` | - | raw |
| `0X4D` | `Monitoring ERR_TPS_MON` | - | raw |
| `0X4E` | `VB` | V | raw × 0.102 |
| `0X4F` | `VLS_CAT_CYCNR_1` | - | raw × 0.0078 |
| `0X50` | `VLS_CAT_CYCNR_2` | - | raw × 0.0078 |
| `0X51` | `VLS_CYC_AFL_RATIO_MV_1` | - | raw × 0.0039 |
| `0X52` | `VLS_CYC_AFL_RATIO_MV_2` | - | raw × 0.0039 |
| `0X53` | `VLS_DOWN_1` | V | raw × 0.005 |
| `0X54` | `VLS_DOWN_1_PREV_DIAG` | V | raw × 0.005 |
| `0X55` | `VLS_DOWN_2` | V | raw × 0.005 |
| `0X56` | `VLS_DOWN_2_PREV_DIAG` | V | raw × 0.005 |
| `0X57` | `VLS_MMV_MAX_UP_1` | V | raw × 0.005 |
| `0X58` | `VLS_MMV_MAX_UP_2` | V | raw × 0.005 |
| `0X59` | `VLS_MMV_MIN_UP_1` | V | raw × 0.005 |
| `0X5A` | `VLS_MMV_MIN_UP_2` | V | raw × 0.005 |
| `0X5B` | `VLS_UP_1` | V | raw × 0.005 |
| `0X5C` | `VLS_UP_2` | V | raw × 0.005 |
| `0X5D` | `VMAF` | V | raw × 0.0196 |
| `0X5E` | `VS` | km/h | raw |
| `0X5F` | `V_AMP_ERR` | V | raw × 0.01953 |
| `0X60` | `V_DUR_IGC_1 HIGH` | ms | raw × 1.3653 |
| `0X61` | `V_DUR_IGC_1 LOW` | ms | raw × 0.0053 |
| `0X62` | `V_DUR_IGC_2 HIGH` | ms | raw × 1.3653 |
| `0X63` | `V_DUR_IGC_2 LOW` | ms | raw × 0.0053 |
| `0X64` | `V_DUR_IGC_3 HIGH` | ms | raw × 1.3653 |
| `0X65` | `V_DUR_IGC_3 LOW` | ms | raw × 0.0053 |
| `0X66` | `V_DUR_IGC_4 HIGH` | ms | raw × 1.3653 |
| `0X67` | `V_DUR_IGC_4 LOW` | ms | raw × 0.0053 |
| `0X68` | `V_DUR_IGC_5 HIGH` | ms | raw × 1.3653 |
| `0X69` | `V_DUR_IGC_5 LOW` | ms | raw × 0.0053 |
| `0X6A` | `V_DUR_IGC_6 HIGH` | ms | raw × 1.3653 |
| `0X6B` | `V_DUR_IGC_6 LOW` | ms | raw × 0.0053 |
| `0X6C` | `V_IGK` | V | raw × 0.102 |
| `0X6D` | `V_LS_DOWN_2` | V | raw × 0.005 |
| `0X6E` | `V_LS_UP_2` | V | raw × 0.005 |
| `0X6F` | `V_PVS_1` | V | raw × 0.0195 |
| `0X70` | `V_PVS_2` | V | raw × 0.0195 |
| `0X71` | `V_REF_1` | V | raw × 0.0392 |
| `0X72` | `V_REF_2` | V | raw × 0.0392 |
| `0X73` | `V_TEG` | V | raw × 0.01953 |
| `0X74` | `V_TPS_1` | V | raw × 0.0195 |
| `0X75` | `V_TPS_2` | V | raw × 0.0195 |
| `0X76` | `Monitoring ERR_MAF_MON` | - | raw |
| `0X77` | `Monitoring ERR_MSR_INH_MON` | - | raw |
| `0X78` | `Monitoring ERR_CRU_INH_MON` | - | raw |
| `0X79` | `V_PVS_2_MC` | V | raw × 0.0195 |
| `0X7A` | `V_PVS_2_MU` | V | raw × 0.0195 |
| `0X7B` | `N_32_MON` | rpm | raw × 32 |
| `0X7C` | `IF_T_SEG_MIS` | hex | raw × 256 |
| `0X7D` | `ECU_STATE` | hex | raw |
| `0X7E` | `PVS_1_BAS` | Grad TPS | raw × 0.4686 |
| `0X7F` | `PVS_2_BAS` | Grad TPS | raw × 0.4686 |
| `0X80` | `V_TPS_1_MON` | V | raw × 0.0195 |
| `0X81` | `V_TPS_2_MON` | V | raw × 0.0195 |
| `0X82` | `MAF_MON` | mg/stk | raw × 5.44706 |
| `0X83` | `MAF_SUB_MMV_MON` | mg/stk | raw × 0.0212 |
| `0X84` | `TQI_MSR_MON` | Nm | raw × 2 |
| `0X85` | `T_MSR_INH_MON` | s | raw × 0.04 |
| `0X86` | `VS_FIL` | km/h | raw × 2 |
| `0X87` | `T_CRU_INH_MON` | s | raw × 0.04 |
| `0X88` | `LV_BRAKE_MON` | - | raw |
| `0X89` | `TQI_SP_MON` | Nm | raw × 2 |
| `0X8A` | `TQI_AV_MON` | Nm | raw × 2 |
| `0X8B` | `PVS_AV_MON` | Grad TPS | raw × 0.4686 |
| `0X8C` | `STATE_IV` | hex | raw |
| `0X8D` | `ISAPWM_ISA` | % | raw × 0.3906 |
| `0X8E` | `T_ACT_LEAK_MES` | s | raw × 25.7 |
| `0X8F` | `STATE_AMT` | hex | raw |
| `0X90` | `STATE_ERR_AMT` | hex | raw |
| `0X91` | `TQI` | Nm | raw × 4.01176 |
| `0X92` | `TQI_AMT` | Nm | raw × 4.01176 |
| `0X93` | `Drucksensor 10=KP120 5=Motorola 0=unbekannt` | -- | raw × 0.05883 |
| `0X94` | `Drucksensor lernen 1=aktiv 2=Fehler` | -- | raw × 0.05883 |
| `0X95` | `Drucksensor Variante lernen` | V | raw × 0.01953 |
| `0X96` | `Drucksensor lernen Zaehler` | -- | raw |
| `0XA0` | `Motorbetriebszustand = Motor steht` | -- | raw |
| `0XA1` | `Motorbetriebszustand = Start` | -- | raw |
| `0XA2` | `Motorbetriebszustand = Leerlauf` | -- | raw |
| `0XA3` | `Motorbetriebszustand = Teillast` | -- | raw |
| `0XA4` | `Motorbetriebszustand = Schub` | -- | raw |
| `0XA5` | `Motorbetriebszustand = Schubabschaltung` | -- | raw |
| `0XA6` | `Motorbetriebszustand = ` | -- | raw |
| `0XA7` | `T_AST` | s | raw × 0.1 |
| `0XA8` | `FTL_RI` | l | raw |
| `0XA9` | `FTL_LE` | l | raw |
| `0XAA` | `TAM_DIF_PLAUS` | Grad C | raw × 0.75 |
| `0XAB` | `TAM_DIF_DIAG` | Grad C | raw × 0.75 |
| `0XAC` | `TCO_DIF_DIAG` | Grad C | raw × 0.75 |
| `0XAD` | `TCO_SUB_DIF_DIAG` | Grad C | raw × 0.75 |
| `0XAE` | `TIA_DIF_DIAG` | Grad C | raw × 0.75 |
| `0XAF` | `TIA_PLAUS_MIN_DIAG` | Grad C | raw × 0.75 − 48 |
| `0XB0` | `TIA_PLAUS_MAX_DIAG` | Grad C | raw × 0.75 − 48 |
| `0XB1` | `T_ES` | min | raw |
| `0XB2` | `TCO_EX_START` | Grad C | raw × 0.75 − 48 |
| `0XB3` | `TCO_EX_PLAUS_LOW` | Grad C | raw × 0.75 − 48 |
| `0XB4` | `TCO_EX_PLAUS_HIGH` | Grad C | raw × 0.75 − 48 |
| `0XB5` | `TCO_EX_DIF_PLAUS` | Grad C | raw × 0.75 |
| `0XB6` | `TCO_RAW` | Grad C | raw × 0.75 − 48 |

## Fault-type texts (`FARTTEXTE`)

| ID | Text |
|---|---|
| `0x01` | Fehler ist nicht abgasrelevant |
| `0x02` | Fehler momentan nicht vorhanden |
| `0x03` | Fehler nicht abgasrelevant |
| `0x04` | Fehler nicht entprellt |
| `0x05` | statischer Fehler |
| `0x06` | Abweichung fett |
| `0x07` | Abweichung mager |
| `0x08` | Adapt.wert ausserhalb Toleranz |
| `0x09` | Adaptionsbedingungen verletzt |
| `0x0A` | Applikationsdaten pruefen |
| `0x0B` | BLS defekt oder BTS klemmt aktiv |
| `0x0C` | BTS defekt |
| `0x0D` | CAN bus_off |
| `0x0E` | EWS-Code unplausibel |
| `0x0F` | FUS aktiv bei Fehlereintrag |
| `0x10` | Federtest und LIH-Check nicht bestanden |
| `0x11` | Federtest/LIH-check nicht bestanden |
| `0x12` | Fehler Sekundaerluftmassenmesser |
| `0x13` | Fehler abgasrelevant |
| `0x14` | Fehler entprellt |
| `0x15` | Fehler ist abgasrelevant |
| `0x16` | Fehler momentan vorhanden |
| `0x17` | Fettspannung nicht erreicht |
| `0x18` | Functional Check TEV n.i.O. |
| `0x19` | Funkenbrenndauer zu klein |
| `0x1A` | Gemischgrenze fett |
| `0x1B` | Gemischgrenze mager |
| `0x1C` | Geraeuschwert zu gering |
| `0x1D` | Grobleck |
| `0x1E` | Hauptrelais nicht in Ordnung |
| `0x1F` | Im Fettbereich zu gross |
| `0x20` | Im Magerbereich zu gross |
| `0x21` | KS Signalleitung -->UBatt |
| `0x22` | KS gegen UB |
| `0x23` | KS nach Masse oder LB |
| `0x24` | KS--> Masse |
| `0x25` | KS--> Masse o. Unterb. |
| `0x26` | KS--> Masse o. Unterbr. |
| `0x27` | KS--> Masse o. Unterbrechung |
| `0x28` | KS--> UB |
| `0x29` | KS--> UB o. Unterbr. |
| `0x2A` | KS--> UBatt |
| `0x2B` | KS--> UBatt o. Unterbr. |
| `0x2C` | KS--> VB |
| `0x2D` | KS-->Masse |
| `0x2E` | KS-->Masse o. Leitungsbruch |
| `0x2F` | KS-->VB |
| `0x30` | KS-->VB oder LB |
| `0x31` | KS-->VB oder Leitungsbruch |
| `0x32` | KS-->VB/Masse o. Leitungsbruch |
| `0x33` | KW - Adaption am Anschlag |
| `0x34` | KW - Zahnfehler |
| `0x35` | Kat-Wirkungsgrad bei Anspringzeit |
| `0x36` | Katalysatorwirkungsgrad zu klein |
| `0x37` | Kleinstleck |
| `0x38` | Kupplungsschalter defekt |
| `0x39` | LL-Drehzahl Abweichung |
| `0x3A` | LLFS klemmt geschlossen |
| `0x3B` | LLFS klemmt offen |
| `0x3C` | MTC-Endstufe |
| `0x3D` | Magerspannung nicht erreicht |
| `0x3E` | Max-Fehler |
| `0x3F` | Min-Fehler |
| `0x40` | Misfire CARB_A |
| `0x41` | Misfire CARB_B1 |
| `0x42` | Misfire CARB_B4 |
| `0x43` | Momentenueberwachung, Regelgrenze ueberschritten |
| `0x44` | Motormoment unplausibel zu Fahrerwunsch |
| `0x45` | Neuadaption erforderlich |
| `0x46` | PVS-Doppelfehler |
| `0x47` | PVS-Spannung unplausibel |
| `0x48` | Plausibilitaetsfehler |
| `0x49` | Plausibilitaetsfehler LM / MDK_IST |
| `0x4A` | Regeldifferenzpruefung |
| `0x4B` | SA-Durchsatz zu gering |
| `0x4C` | SA-Durchsatz zu gross |
| `0x4D` | SAV oder SA-Schlauch blockiert |
| `0x4E` | SL-Durchsatz zu gering |
| `0x4F` | SLV klemmt offen |
| `0x50` | Sekundaerluftpumpe nicht aktiv |
| `0x51` | Sekundaerluftventil klemmt offen |
| `0x52` | Signal nicht plausibel |
| `0x53` | Signal unplausibel |
| `0x54` | Signale nicht plausibel |
| `0x55` | Sonde nicht mehr betriebswarm |
| `0x56` | Sonde zu langsam |
| `0x57` | Sondenheizung defekt |
| `0x58` | Sondensignal nach SA unplausibel |
| `0x59` | Spannungsregler PVS-Potis fehlerhaft |
| `0x5A` | Spg.-Werte bei LIH-Adaption nicht zul. |
| `0x5B` | Spg.-Werte bei UMA-Adaption nicht zul. |
| `0x5C` | Sprungzeit zu gross |
| `0x5D` | Startwert nicht akzeptiert |
| `0x5E` | Steuergeraet defekt |
| `0x5F` | TCO unplausibel |
| `0x60` | TKW_MAX-Plausibilitaet |
| `0x61` | TPS-Poti 1 unplausibel zur Luftmasse |
| `0x62` | TPS-Poti 2 unplausibel zur Luftmasse |
| `0x63` | Tastverhaeltnis &lt; 1s ueberschritten |
| `0x64` | Tastverhaeltnis > 1s ueberschritten |
| `0x65` | Thermostat klemmt offen |
| `0x66` | Timeout abgelaufen |
| `0x67` | Timeoutzeit erreicht |
| `0x68` | Toggle-Bit-Periode falsch |
| `0x69` | Unterbr. Masseleitung |
| `0x6A` | Unterbrechung |
| `0x6B` | Unterbrechung Messwiderstand |
| `0x6C` | VANOS blockiert/schwergaengig |
| `0x6D` | Wipptaster defekt |
| `0x6E` | ZSR Fehler (>2 Zyl.) |
| `0x6F` | im Fettbereich zu gross |
| `0x70` | im Mager- u. Fettbereich zu gross |
| `0x71` | im Magerbereich zu gross |
| `0x72` | kein Signal |
| `0x73` | kein Zuendfunke |
| `0x74` | sporadischer Fehler |
| `0x75` | von fett nach mager zu gross |
| `0x76` | von mager nach fett zu gross |
| `0x77` | zu gross |
| `0x78` | Uebertragung-/Parity-Fehler |
| `0x79` | Zufallszahl hat nicht weitergeschaltet |
| `0x7A` | gleichzeitige Betaetigung Gas + Bremse |
| `0x7B` | Signalfehler |
| `0x7C` | Startwert nicht akzeptiert/Zufallszahl nicht geaendert |
| `0x7D` | SSG-Eingriff unplausibel |
| `0x7E` | SSG-Moment unplausibel |
| `0x7F` | Timeout Message Counter |
| `0x80` | Wert im Bootbereich unplausibel |
| `0x81` | Fehlerwert im Bootbereich abgelegt |
| `0x82` | Lernen fehlgeschlagen |
| `0x83` | CARB-Fehler |
| `0x84` | Hauptrelais schaltet nicht / verzoegert |
| `0x85` | Motortemperatursensor konstant |
| `0x86` | Kuehlerauslasstemperatursensorsignal zu hoch nach Start |
| `0x87` | Kuehlerauslasstemperatursensorsignal unplausibel |
| `0x88` | Ansauglufttemperatursensorsignal unplausibel |
| `0x89` | Abstellzeit unplausibel |
| `0x8A` | Abstellzeit ueber CAN-Bus unplausibel |
| `0x8B` | Tankfuellstand ueber CAN-Bus unplausibel |
| `0x8C` | Tankfuellstand unplausibel |
| `0x8D` | Umgebungstemperatur ueber CAN-Bus unplausibel |
| `0x8E` | Umgebungstemperatur unplausibel |
