#### `12 05 0B 03`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 3–4 | `N` | u16be | raw | 1/min | `STATUS_MOTORDREHZAHL` |
| 5 | `VS` | u8 | raw | km/h | `STATUS_GESCHWINDIGKEIT` |
| 6–7 | `PVS_AV` | u16be | raw × 0.0018311 | GradPWG | `STATUS_PEDALWERT` |
| 8–9 | `TPS_AV_PRJ` | u16be | raw × 0.0018311 | GradDK | `STATUS_DK_WERT` |
| 10–11 | `MAF_KGH` | u16be | raw × 0.25 | kg/h | `STATUS_LMM_MASSE` |
| 12 | `TIA` | u8 | raw × 0.75 − 48 | GradC | `STATUS_AN_LUFTTEMPERATUR_MWB` |
| 13 | `TCO` | u8 | raw × 0.75 − 48 | GradC | `STATUS_MOTORTEMPERATUR_MWB` |
| 14 | `TOIL` | u8 | raw × 0.796 − 48 | GradC | `STATUS_OEL_TEMPERATUR_MWB` |
| 15 | `TCO_EX` | u8 | raw × 0.75 − 48 | GradC | `STATUS_KUEHLW_AUSL_TEMPERATUR_MWB` |
| 16 | `IGA_1` | u8 | −raw × 0.375 + 72 | GradKW | `STATUS_ZUENDWINKEL` |
| 17–18 | `TI_BANK_1` | u16be | raw × 0.0053333 | ms | `STATUS_EINSPRITZZEIT` |
| 19–20 | `ISAPWM_IS` | s16be | raw × 0.0015 | % | `STATUS_LL_INTEGRATOR` |
| 21–22 | `ISAPWM_ISA` | u16be | raw × 0.0015 | % | `STATUS_LL_STELLER_TV` |
| 23 | `CAM_AV_IN` | u8 | raw × 0.375 + 60 | GradKW | `STATUS_VANOS_NW_LAGE_EINLASS` |
| 24 | `CAM_AV_EX` | s8 | −raw × 0.375 − 60 | GradKW | `STATUS_VANOS_NW_LAGE_EINLASS` |
| 25 | `VB_IGK` | u8 | raw × 0.10156 | V | `STATUS_KL15` |
| 26–27 | `LAM_1` | u16be | raw × 0.00001526 + 0.5 | - | `STATUS_LAMBDA_INTEGRATOR_1` |
| 26–27 | `LAM_1V` | u16be | raw × 0.0015259 − 50 | % | `STATUS_LAMBDA_INTEGRATOR_1` |
| 28–29 | `LAM_2` | u16be | raw × 0.00001526 + 0.5 | - | `STATUS_LAMBDA_INTEGRATOR_2` |
| 28–29 | `LAM_2V` | u16be | raw × 0.0015259 − 50 | % | `STATUS_LAMBDA_INTEGRATOR_2` |
| 30 | `LSHPWM_UP_1` | u8 | raw × 0.391 | % | `STATUS_LS_VKAT_HEIZUNG_TV_1` |
| 31 | `LSHPWM_UP_2` | u8 | raw × 0.391 | % | `STATUS_LS_VKAT_HEIZUNG_TV_2` |
| 32 | `LSHPWM_DOWN_1` | u8 | raw × 0.391 | % | `STATUS_LS_NKAT_HEIZUNG_TV_1` |
| 33 | `LSHPWM_DOWN_2` | u8 | raw × 0.391 | % | `STATUS_LS_NKAT_HEIZUNG_TV_2` |
| 34–35 | `MAF_MES` | u16be | raw × 0.0212 | mg/HUB | `STATUS_LAST` |
| 36–37 | `NL_2` | u16be | raw × 0.0000778 | V | `STATUS_K_MW_2` |
| 38–39 | `NL_5` | u16be | raw × 0.0000778 | V | `STATUS_K_MW_5` |
| 40 | `ECFPWM_ECF` | u8 | raw × 0.39063 | % | `STATUS_DREHZAHL_E_LUEFTER_VON_AC` |
| 41–42 | `AMP_MES` | u16be | raw × 0.08292 | hPa | `STATUS_LUFTDRUCK` |
| 43 | `VB` | u8 | raw × 0.10156 | V | `STATUS_UBATT` |

#### `12 05 0B 90`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 3 | `CAM_AV_IN` | u8 | raw × 0.375 + 60 | GradKW | `STATUS_VANOS_NW_LAGE_IST_SOLL_REF_EINLASS` |
| 4 | `CAM_SP_IN` | u8 | raw × 0.375 + 60 | GradKW | `STATUS_VANOS_NW_LAGE_IST_SOLL_REF_EINLASS` |
| 5–6 | `CAM_REF_IN` | u16be | raw × 0.001465 + 60 | GradKW | `STATUS_VANOS_NW_LAGE_IST_SOLL_REF_EINLASS` |
| 7 | `CAM_AD_IN` | s8 | raw × 0.375 | GradKW | `STATUS_VANOS_NW_FLANKENADAPTION` |
| 8 | `CAM_AV_IN_RAW` | u8 | raw × 0.375 + 60 | GradKW | `STATUS_VANOS_NW_ROHWERT` |
| 9 | `CAM_AV_EX` | u8 | −raw × 0.375 − 60 | GradKW | `STATUS_VANOS_NW_LAGE_IST_SOLL_REF_AUSLASS` |
| 10 | `CAM_SP_EX` | u8 | −raw × 0.375 − 60 | GradKW | `STATUS_VANOS_NW_LAGE_IST_SOLL_REF_AUSLASS` |
| 11–12 | `CAM_REF_EX` | u16be | −raw × 0.001465 − 60 | GradKW | `STATUS_VANOS_NW_LAGE_IST_SOLL_REF_AUSLASS` |
| 13 | `CAM_AD_EX` | s8 | raw × 0.375 | GradKW | `STATUS_VANOS_NW_FLANKENADAPTION` |
| 14 | `CAM_AV_EX_RAW` | u8 | −raw × 0.375 − 60 | GradKW | `STATUS_VANOS_NW_ROHWERT` |

#### `12 05 0B 91`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 4–5 | `TI_AD_ADD_MMV_1` | u16be | raw × 0.004 − 131.072 | ms | `STATUS_ADD` |
| 6–7 | `TI_AD_FAC_MMV_1` | u16be | raw × 0.001526 − 50 | % | `STATUS_MUL` |
| 8–9 | `TI_AD_ADD_MMV_2` | u16be | raw × 0.004 − 131.072 | ms | `STATUS_ADD_2` |
| 10–11 | `TI_AD_FAC_MMV_2` | u16be | raw × 0.001526 − 50 | % | `STATUS_MUL_2` |

#### `12 05 0B 92`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 3–4 | `ISAPWM_AD_MMV_IS` | s16be | raw × 0.001526 | % | `STATUS_LL_ADAPTION` |
| 5–6 | `ISAPWM_DRI_AD_MMV_IS` | s16be | raw × 0.001526 | % | `STATUS_LL_FS_ADAPTION` |
| 7–8 | `ISAPWM_ACCIN_AD_MMV_IS` | s16be | raw × 0.001526 | % | `STATUS_LL_KK_ADAPTION` |
| 9–10 | `PVS_AV_1` | u16be | raw × 0.0018311 | GradPWG | `STATUS_PWG1_WINKEL` |
| 11–12 | `PVS_AV_2` | u16be | raw × 0.0018311 | GradPWG | `STATUS_PWG2_WINKEL` |
| 13–14 | `TPS_AV_1` | u16be | raw × 0.007294 | GradDK | `STATUS_DK1_WINKEL` |
| 15–16 | `TPS_AV_2` | u16be | raw × 0.007294 | GradDK | `STATUS_DK2_WINKEL` |
| 17–18 | `V_TPS_AD_BOL_1` | u16be | raw × 0.0048828 | V | `STATUS_DK_ADAP_UMA_MECH` |
| 19–20 | `V_TPS_AD_BOL_2` | u16be | raw × 0.0048828 | V | `STATUS_DK_ADAP_UMA_MECH` |
| 21–22 | `V_TPS_AD_EL_BOL_1` | u16be | raw × 0.0048828 | V | `STATUS_DK_ADAP_UMA_EL` |
| 23–24 | `V_TPS_AD_EL_BOL_2` | u16be | raw × 0.0048828 | V | `STATUS_DK_ADAP_UMA_EL` |
| 25–26 | `V_TPS_AD_LIH_1` | u16be | raw × 0.0048828 | V | `STATUS_DK_ADAP_UMA_LIH` |
| 27–28 | `V_TPS_AD_LIH_2` | u16be | raw × 0.0048828 | V | `STATUS_DK_ADAP_UMA_LIH` |

#### `12 05 0B 93`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 3–4 | `FAC_RON_AD` | u16be | raw × 0.00001526 | - | `STATUS_KR` |

#### `12 05 0B 96`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 3–4 | `TQI_LIM_DIF_CTL_ACT_MAX` | s16be | raw | Nm | `STATUS_MAX_EINGRIFF` |
| 5–6 | `T_TQI_LIM_MAX_SAVE` | u16be | raw × 0.01 | s | `STATUS_MAX_ZEITEINGRIFF` |
| 7–8 | `TQI_LIM_CTR` | u16be | raw | – | `STATUS_ANZAHL_EINGRIFFE` |
| 9 | `E_N_32` | u8 | raw × 32 | 1/min | `STATUS_MOTORDREHZAHL_EINGRIFF` |
| 10 | `E_TCO` | u8 | raw × 0.75 − 48 | GradC | `STATUS_MOTORTEMP_EINGRIFF` |
| 11–12 | `E_PVS_AV` | u16be | raw × 0.0018311 | GradPWG | `STATUS_PEDALWERT_EINGRIFF` |
| 13–14 | `E_TPS_AV_PRJ` | u16be | raw × 0.0018311 | GradDK | `STATUS_DK_WERT_EINGRIFF` |
| 15–16 | `E_ISAPWM_ISA` | u16be | raw × 0.0015 | % | `STATUS_LL_STELLER_EINGRIFF` |
| 17–18 | `E_MAF_KGH` | u16be | raw × 0.25 | kg/h | `STATUS_LMM_MASSE_EINGRIFF` |
| 19–20 | `E_AMP_MES` | u16be | raw × 0.08292 | hPa | `STATUS_LUFTDRUCK_EINGRIFF` |

#### `12 05 0B 97`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 3–4 | `CTR_DMTL_ACT` | u16be | raw | – | `STATUS_FREIGABEZAEHLER_DMTL` |
| 5–6 | `CTR_CUR_DMTL_REF_DIF_MAX` | u16be | raw | – | `STATUS_MESS_ABBRUCH_DMTL` |
| 7–8 | `CTR_ROUGH_LEAK_MES` | u16be | raw | – | `STATUS_GROBLECKMESSUNG_DMTL` |
| 9–10 | `CTR_SMALL_LEAK_MES` | u16be | raw | – | `STATUS_FEINLECKMESSUNG_DMTL` |
| 11 | `STATE_DMTL_EOL` | u8 | raw | – | `STATUS_DMTL_EOL` |

#### `12 05 0B 98`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 3 | `CTR_BLS_PVS` | u8 | raw | – | `STATUS_FUSSHEBELFEHLBEDIENUNG` |
| 4–5 | `KM_CTR_PVS_BLS` | u16be | raw × 10 | km | `STATUS_FUSSHEBELFEHLBEDIENUNG` |

#### `12 05 0B 99`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 3–4 | `CAT_DIAG_1` | u16be | raw × 0.0039 | – | `STATUS_DIAGNOSEWERTE_KAT_LS_SEK` |
| 5–6 | `CAT_DIAG_2` | u16be | raw × 0.0039 | – | `STATUS_DIAGNOSEWERTE_KAT_LS_SEK` |
| 7–8 | `VLS_CYC_AFR_RATIO_MV_1` | u16be | raw × 0.0039 | – | `STATUS_DIAGNOSEWERTE_KAT_LS_SEK` |
| 9–10 | `VLS_CYC_AFR_RATIO_MV_2` | u16be | raw × 0.0039 | – | `STATUS_DIAGNOSEWERTE_KAT_LS_SEK` |
| 11–12 | `VLS_CYC_AFL_RATIO_MV_1` | u16be | raw × 0.0039 | – | `STATUS_DIAGNOSEWERTE_KAT_LS_SEK` |
| 13–14 | `VLS_CYC_AFL_RATIO_MV_2` | u16be | raw × 0.0039 | – | `STATUS_DIAGNOSEWERTE_KAT_LS_SEK` |
| 15–16 | `SUM_AFL_VLS_SA_DIAG_1` | u16be | raw | – | `STATUS_DIAGNOSEWERTE_KAT_LS_SEK` |
| 17–18 | `SUM_AFL_VLS_SA_DIAG_2` | u16be | raw | – | `STATUS_DIAGNOSEWERTE_KAT_LS_SEK` |
| 19–20 | `SAF_DIAG_MAX` | u16be | raw × 0.00390625 | kg/h | `STATUS_DIAGNOSEWERTE_KAT_LS_SEK` |
| 21–22 | `SAF_DIAG_MIN` | u16be | raw × 0.00390625 | kg/h | `STATUS_DIAGNOSEWERTE_KAT_LS_SEK` |

#### `12 05 0B A2`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 3–4 | `N_LIM` | u16be | raw × 0.15625 | 1/min | `STATUS_MAX_UEBERDREHZAHL` |
| 5–6 | `TRT_N_LIM` | u16be | raw × 6 | min | `STATUS_BETRIEB_UEBERDREHZAHL` |
| 7 | `N_LIM_CRT` | u8 | raw | – | `STATUS_ZAEHLER_UEBERDREHZAHL` |

#### `12 05 0B A3`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 7–8 | `DIS_MIL` | u16be | raw | km | `STATUS_KM_MIL` |

#### `12 05 0B B0`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 3–4 | `K_PVS_AV` | u16be | raw × 0.0018311 | GradPWG | `STATUS_KALTTEST_1` |
| 5–6 | `K_TPS_AV_PRJ` | u16be | raw × 0.0018311 | GradDK | `STATUS_KALTTEST_1` |
| 7–8 | `K_ISAPWM_ISA` | u16be | raw × 0.0015 | % | `STATUS_KALTTEST_1` |
| 9–10 | `K_MAF_KGH` | u16be | raw × 0.25 | kg/h | `STATUS_KALTTEST_1` |
| 11–12 | `K_N` | u16be | raw | 1/min | `STATUS_KALTTEST_1` |
| 13–14 | `K_NL_2` | u16be | raw × 0.0000778 | V | `STATUS_KALTTEST_1` |
| 15–16 | `K_NL_5` | u16be | raw × 0.0000778 | V | `STATUS_KALTTEST_1` |
| 17 | `K_TOIL` | u8 | raw × 0.796 − 48 | GradC | `STATUS_KALTTEST_1` |
| 18 | `K_TCO` | u8 | raw × 0.75 − 48 | GradC | `STATUS_KALTTEST_1` |
| 19 | `K_TIA` | u8 | raw × 0.75 − 48 | GradC | `STATUS_KALTTEST_1` |

#### `12 05 0B B1`

| Bytes | Name | Type | Value | Unit | Job |
|---|---|---|---|---|---|
| 3 | `K_CAM_AV_IN` | u8 | raw × 0.375 + 60 | GradKW | `STATUS_KALTTEST_2` |
| 4 | `K_CAM_AV_EX` | u8 | −raw × 0.375 − 60 | GradKW | `STATUS_KALTTEST_2` |
| 5–6 | `K_CAM_REF_IN` | u16be | raw × 0.001465 + 60 | GradKW | `STATUS_KALTTEST_2` |
| 7–8 | `K_CAM_REF_EX` | u16be | −raw × 0.001465 − 60 | GradKW | `STATUS_KALTTEST_2` |
| 9 | `K_CAM_SP_IN` | u8 | raw × 0.375 + 60 | GradKW | `STATUS_KALTTEST_2` |
| 10 | `K_CAM_SP_EX` | u8 | −raw × 0.375 − 60 | GradKW | `STATUS_KALTTEST_2` |
| 11 | `K_CAM_AV_IN_RAW` | u8 | raw × 0.375 + 60 | GradKW | `STATUS_KALTTEST_2` |
| 12 | `K_CAM_AV_EX_RAW` | u8 | −raw × 0.375 − 60 | GradKW | `STATUS_KALTTEST_2` |
| 13 | `K_CAM_AD_IN` | s8 | raw × 0.375 | GradKW | `STATUS_KALTTEST_2` |
| 14 | `K_CAM_AD_EX` | s8 | raw × 0.375 | GradKW | `STATUS_KALTTEST_2` |
