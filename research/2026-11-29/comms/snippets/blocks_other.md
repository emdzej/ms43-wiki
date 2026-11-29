#### `12 07 22 95 00 00`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 5–6 | `TPS_SP` | u16be | raw × 0.007294 | GradTPS | `STEUERN_KTEST_MDK` |

#### `12 05 2B 01`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 4 | `SUM_CPPWM_DIAGCPS` | u8 | raw | – | `STATUS_SYSTEMCHECK_TEV` |
| 5 | `SUM_DIAG_DIAGCPS` | u8 | raw | – | `STATUS_SYSTEMCHECK_TEV` |

#### `12 05 2B 02`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 4–5 | `SAF_DIAG_MAX` | u16be | raw × 0.00390625 | kg/h | `STATUS_SYSTEMCHECK_SEK_LUFT_SAF` |
| 4–5 | `SUM_AFL_VLS_SA_DIAG_1` | u16be | raw | – | `STATUS_SYSTEMCHECK_SEK_LUFT` |
| 6–7 | `SAF_DIAG_MIN` | u16be | raw × 0.00390625 | kg/h | `STATUS_SYSTEMCHECK_SEK_LUFT_SAF` |
| 6–7 | `SUM_AFL_VLS_SA_DIAG_2` | u16be | raw | – | `STATUS_SYSTEMCHECK_SEK_LUFT` |
| 8–9 | `SA_FLAGS` | u16be | raw | – | `STATUS_SYSTEMCHECK_SEK_LUFT` |

#### `12 05 2B 03`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 5–6 | `CUR_DMTL_REF_LEAK` | u16be | raw × 0.006104 | mA | `STATUS_SYSTEMCHECK_DMTL` |
| 7–8 | `CUR_DMTL_ROUGH_LEAK` | u16be | raw × 0.006104 | mA | `STATUS_SYSTEMCHECK_DMTL` |
| 9–10 | `CUR_DMTL` | u16be | raw × 0.006104 | mA | `STATUS_SYSTEMCHECK_DMTL` |

#### `12 05 2B 04`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 4 | `VLS_MMV_MIN_UP_1` | u8 | raw × 0.005 | V | `STATUS_SYSTEMCHECK_SONDENHEIZUNG` |
| 5 | `VLS_MMV_MAX_UP_1` | u8 | raw × 0.005 | V | `STATUS_SYSTEMCHECK_SONDENHEIZUNG` |
| 6 | `VLS_MMV_MIN_UP_2` | u8 | raw × 0.005 | V | `STATUS_SYSTEMCHECK_SONDENHEIZUNG` |
| 7 | `VLS_MMV_MAX_UP_2` | u8 | raw × 0.005 | V | `STATUS_SYSTEMCHECK_SONDENHEIZUNG` |
| 8–9 | `R_LS_UP_1` | u16be | raw | Ohm | `STATUS_SYSTEMCHECK_SONDENHEIZUNG` |
| 10–11 | `R_LS_UP_2` | u16be | raw | Ohm | `STATUS_SYSTEMCHECK_SONDENHEIZUNG` |
| 12–13 | `R_LS_DOWN_1` | u16be | raw | Ohm | `STATUS_SYSTEMCHECK_SONDENHEIZUNG` |
| 14–15 | `R_LS_DOWN_2` | u16be | raw | Ohm | `STATUS_SYSTEMCHECK_SONDENHEIZUNG` |

#### `12 05 2B 05`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 4–5 | `ER_QUO_1` | s16be | raw × 0.00122 | - | `STATUS_SYSTEMCHECK_LAUFUNRUHE` |
| 6–7 | `ER_QUO_5` | s16be | raw × 0.00122 | - | `STATUS_SYSTEMCHECK_LAUFUNRUHE` |
| 8–9 | `ER_QUO_3` | s16be | raw × 0.00122 | - | `STATUS_SYSTEMCHECK_LAUFUNRUHE` |
| 10–11 | `ER_QUO_6` | s16be | raw × 0.00122 | - | `STATUS_SYSTEMCHECK_LAUFUNRUHE` |
| 12–13 | `ER_QUO_2` | s16be | raw × 0.00122 | - | `STATUS_SYSTEMCHECK_LAUFUNRUHE` |
| 14–15 | `ER_QUO_4` | s16be | raw × 0.00122 | - | `STATUS_SYSTEMCHECK_LAUFUNRUHE` |
| 16–17 | `MIS_SUM_CARB_1` | u16be | raw | - | `STATUS_SYSTEMCHECK_LAUFUNRUHE` |
| 18–19 | `MIS_SUM_CARB_5` | u16be | raw | - | `STATUS_SYSTEMCHECK_LAUFUNRUHE` |
| 20–21 | `MIS_SUM_CARB_3` | u16be | raw | - | `STATUS_SYSTEMCHECK_LAUFUNRUHE` |
| 22–23 | `MIS_SUM_CARB_6` | u16be | raw | - | `STATUS_SYSTEMCHECK_LAUFUNRUHE` |
| 24–25 | `MIS_SUM_CARB_2` | u16be | raw | - | `STATUS_SYSTEMCHECK_LAUFUNRUHE` |
| 26–27 | `MIS_SUM_CARB_4` | u16be | raw | - | `STATUS_SYSTEMCHECK_LAUFUNRUHE` |

#### `12 05 2B 06`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 4 | `VLS_EOL_R_1` | u8 | raw × 0.005 | V | `STATUS_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN` |
| 5 | `VLS_EOL_R_2` | u8 | raw × 0.005 | V | `STATUS_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN` |
| 6 | `VLS_CAT_EOL_R_1` | u8 | raw × 0.005 | V | `STATUS_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN` |
| 7 | `VLS_CAT_EOL_R_2` | u8 | raw × 0.005 | V | `STATUS_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN` |
| 8 | `VLS_EOL_L_1` | u8 | raw × 0.005 | V | `STATUS_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN` |
| 9 | `VLS_EOL_L_2` | u8 | raw × 0.005 | V | `STATUS_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN` |
| 10 | `VLS_CAT_EOL_L_1` | u8 | raw × 0.005 | V | `STATUS_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN` |
| 11 | `VLS_CAT_EOL_L_2` | u8 | raw × 0.005 | V | `STATUS_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN` |
| 12–13 | `MAF_INT_VLS_EOL` | u16be | raw × 0.0277778 | g | `STATUS_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN` |

#### `12 05 2B 81`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 4–5 | `SAF_KGH` | u16be | raw × 0.015625 | kg/h | `STATUS_SYSTEMCHECK_SEK_LUFT_PUMPE` |

#### `12 05 2B 83`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 5 | `ECTPWM_STAT` | u8 | raw × 0.3922 | % | `STATUS_SYSTEMCHECK_KENNFELDTHERMOSTAT` |

#### `12 05 2B 95`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 4–5 | `TPS_AV` | u16be | raw × 0.007294 | GRAD DK | `STATUS_SYSTEMCHECK_DK_WINKEL` |

#### `12 05 2B A0`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 4 | `T_CAM_IN_LATE_EARLY` | u8 | raw × 0.01 | s | `STATUS_VERSTELLZEIT_MESS_VANOS_E` |
| 5 | `T_CAM_IN_EARLY_LATE` | u8 | raw × 0.01 | s | `STATUS_VERSTELLZEIT_MESS_VANOS_E` |

#### `12 05 2B A1`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 4 | `T_CAM_EX_LATE_EARLY` | u8 | raw × 0.01 | s | `STATUS_VERSTELLZEIT_MESS_VANOS_A` |
| 5 | `T_CAM_EX_EARLY_LATE` | u8 | raw × 0.01 | s | `STATUS_VERSTELLZEIT_MESS_VANOS_A` |

#### `12 05 2B A2`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 4 | `CAM_DIF_THICK_IN` | s8 | raw × 0.375 | GradKW | `STATUS_DICHTHEIT_MESS_VANOS_E` |

#### `12 05 2B A3`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 4 | `CAM_DIF_THICK_EX` | s8 | raw × 0.375 | GradKW | `STATUS_DICHTHEIT_MESS_VANOS_A` |

#### `12 05 40 0A`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 3 | `C_DS2_FCO_FAC` | s8 | raw × 0.001 | – | `VERBRAUCH_ABGLEICH_LESEN` |
