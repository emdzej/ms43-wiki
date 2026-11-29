### Identification, session and memory (17)

| Job | Request | Arguments | Results | SGBD comment |
|---|---|---|---|---|
| `INFO` ¹ | – | – | `ECU`, `ORIGIN`, `REVISION`, `AUTHOR` +3 more | Information SGBD |
| `INITIALISIERUNG` ¹ | – | – | `DONE` | Default Init-Job |
| `ECU_CONFIG` | `12 05 0B 94`<br>`12 04 00`<br>`12 09 06 00 07 09 47 xx` | – | `GE_VORHANDEN`, `KAT_VORHANDEN`, `ZWEI_FLUTIG`, `EIN_FLUTIG` +12 more | Ident-Daten fuer DME |
| `ABGAS_VARIANTE_LESEN` ¹ | `12 05 0B 94` | – | `ABGAS_VARIANTE_WERT`, `ABGAS_VARIANTE_ZWEIFL_WERT`, `ABGAS_VARIANTE_EINFL_WERT`, `ABGAS_VARIANTE_REGEL_WERT` +2 more | Auslesen der Abgasvariante |
| `PRUEFSTEMPEL_LESEN` | `12 04 0E` | – | `BYTE1`, `BYTE2`, `BYTE3` | Auslesen des Pruefstempels |
| `PRUEFSTEMPEL_SCHREIBEN` | `12 07 0F xx xx xx` | `BYTE1`, `BYTE2`, `BYTE3` | – | Beschreiben des Pruefstempels Es muessen immer alle drei Argumente im Bereich von 0-255 bzw. 0x00-0xFF uebergeben werden. |
| `SPEICHER_LIN_LESEN` ¹ | `12 09 06 00 xx xx xx xx` | `SPEICHER_LIN_LESEN_ADRESSE`, `SPEICHER_LIN_LESEN_ANZAHL_BYTE` | `SPEICHER_LIN_LESEN_WERT` | Beliebige RAM - Zellen auslesen |
| `AIF_LESEN` ¹ | `12 04 0D`<br>`12 09 06 00 xx xx xx 2E` | – | `AIF_FG_NR`, `AIF_DATUM`, `AIF_AENDERUNGS_INDEX`, `AIF_SW_NR` +6 more | Auslesen des Anwender-Info-Feldes |
| `IDENT` ¹ | `12 04 00` | – | `ID_BMW_NR`, `ID_HW_NR`, `ID_COD_INDEX`, `ID_DIAG_INDEX` +15 more | Ident-Daten fuer DME |
| `IDENT_AIF` | `12 04 00`<br>`12 04 0D`<br>`12 09 06 00 xx xx xx 2E` | – | `ID_BMW_NR`, `ID_HW_NR`, `ID_COD_INDEX`, `ID_DIAG_INDEX` +17 more | Ident und AIF zusammen lesen |
| `PRUEFCODE_LESEN` | `12 04 00`<br>`12 04 0D`<br>`12 09 06 00 xx xx xx 2E`<br>`12 05 04 00`<br>`12 05 04 01` | – | `PRUEFCODE` | Pruefcode-Daten in Hex auslesen |
| `DIAGNOSE_STOP` | `12 05 23 xx` | `FUNKTIONSBYTE` | – | Einzelne  Diagnosefunktionen beenden |
| `SEED_KEY` | `12 08 90 42 4D 57 xx`<br>`12 08 90 xx xx xx xx` | – | `STAT_SEED_KEY`, `Z_ZAHL` | Schutzmechanismus SEED_KEY |
| `DIAGNOSE_AUFRECHT` | `12 04 9E` | – | – | Diagnosefunktionen erhalten |
| `DIAGNOSE_ENDE` ¹ | `12 06 41 0A xx`<br>`12 04 9F` | – | – | Diagnose beenden |
| `STATUS_CODIER_CHECKSUMME` | `12 04 0A` | – | `STAT_CHECKSUMME_WERT` | Codier - Checksumme abfragen |
| `STATUS_DATENSATZ` | `12 09 06 00 07 00 00 08` | – | `DATENSATZ` | applizierten DatenSatz auslesen |

### Fault memory (5)

| Job | Request | Arguments | Results | SGBD comment |
|---|---|---|---|---|
| `FS_LESEN` | `12 04 00`<br>`12 05 04 00`<br>`12 05 04 01` | – | `F_ANZ_NR`, `F_ORT_NR`, `F_ORT_TEXT`, `F_HFK` +43 more | Auslesen des Fehlerspeichers |
| `FS_SELEKTIV_LOESCHEN` | `12 05 04 00`<br>`12 05 04 01`<br>`12 04 05` | `FEHLER_0`, `FEHLER_1`, `FEHLER_2`, `FEHLER_3`, `FEHLER_4`, `FEHLER_5`, `FEHLER_6`, `FEHLER_7`, `FEHLER_8`, `FEHLER_9` | – | Auslesen des Fehlerspeichers |
| `FS_QUICK_LESEN` ¹ | `12 05 04 00` | – | `F_ANZ_NR`, `F_BSZ_AKT`, `F_BSZ_ALT` | Auslesen des QUICK Fehlerspeichers |
| `FS_SHADOW_LESEN` ¹ | `12 05 14 01` | – | `F_ANZ_NR`, `F_ORT_NR`, `F_ORT_TEXT`, `F_HFK` +37 more | Auslesen des Fehlerspeichers |
| `FS_LOESCHEN` ¹ | `12 04 05` | – | – | Loeschen des Fehlerspeichers |

### Live data (STATUS_*) (93)

| Job | Request | Arguments | Results | SGBD comment |
|---|---|---|---|---|
| `STATUS_AN_LUFTTEMPERATUR_ADC` | `12 09 0B 02 0E 00 00 00` | – | `STAT_AN_LUFTTEMPERATUR_ADC_WERT`, `STAT_AN_LUFTTEMPERATUR_ADC_EINH` | Temperatur Ansaugluft ueber ADC-Kanal lesen |
| `STATUS_L_SONDE` ¹ | `12 09 0B 02 0E 00 00 01` | – | `STAT_L_SONDE_WERT`, `STAT_L_SONDE_EINH` | Lambdasondenspannung Sonde 1 |
| `STATUS_LS_VKAT_SIGNAL_1` | `12 09 0B 02 0E 00 00 01` | – | `STAT_LS_VKAT_SIGNAL_1_WERT`, `STAT_LS_VKAT_SIGNAL_1_EINH` | Lambdasondenspannung Sonde 1 |
| `STATUS_L_SONDE_2` ¹ | `12 09 0B 02 0E 00 00 02` | – | `STAT_L_SONDE_2_WERT`, `STAT_L_SONDE_2_EINH` | Lambdasondenspannung Sonde 2 |
| `STATUS_LS_VKAT_SIGNAL_2` | `12 09 0B 02 0E 00 00 02` | – | `STAT_LS_VKAT_SIGNAL_2_WERT`, `STAT_LS_VKAT_SIGNAL_2_EINH` | Lambdasondenspannung Sonde 2 |
| `STATUS_MOTORTEMPERATUR_ADC` | `12 09 0B 02 0E 00 00 03` | – | `STAT_MOTORTEMPERATUR_ADC_WERT`, `STAT_MOTORTEMPERATUR_ADC_EINH` | Motortemperatur ueber ADC-Kanal lesen |
| `STATUS_ZSI` | `12 09 0B 02 0E 00 00 04` | – | `STAT_ZSI_WERT`, `STAT_ZSI_EINH` | Lambdasondenspannung Sonde 2 |
| `STATUS_OEL_TEMPERATUR_ADC` | `12 09 0B 02 0E 00 00 05` | – | `STAT_OEL_TEMPERATUR_ADC_WERT`, `STAT_OEL_TEMPERATUR_ADC_EINH` | Oeltemperatur ueber ADC-Kanal lesen |
| `STATUS_LMM_SPANNUNG` | `12 09 0B 02 0E 00 00 06` | – | `STAT_LMM_SPANNUNG_WERT`, `STAT_LMM_SPANNUNG_EINH` | Spannungssignal Luftmassenmesser (HFM) auslesen |
| `STATUS_UBATT_ADC` | `12 09 0B 02 0E 00 00 07` | – | `STAT_UBATT_ADC_WERT`, `STAT_UBATT_ADC_EINH` | Spannungssignal Batterie auslesen |
| `STATUS_PWG_POTI_SPANNUNG` ¹ | `12 09 0B 02 0E 00 00 08`<br>`12 09 0B 02 0E 00 00 09` | – | `STAT_PWG_POTI_SPANNUNG_1_WERT`, `STAT_PWG_POTI_SPANNUNG_2_WERT`, `STAT_PWG_POTI_SPANNUNG_EINH`, `STAT_ROHWERT1` +1 more | Potispannung Pedalwertgeber auslesen |
| `STATUS_MDK_POTI_SPANNUNG` ¹ | `12 09 0B 02 0E 00 00 0A`<br>`12 09 0B 02 0E 00 00 0B` | – | `STAT_MDK_POTI_SPANNUNG_1_WERT`, `STAT_MDK_POTI_SPANNUNG_2_WERT`, `STAT_MDK_POTI_SPANNUNG_EINH` | Potentiometer Motordrosselklappe auslesen |
| `STATUS_KUEHLW_AUSL_TEMPERATUR_ADC` | `12 09 0B 02 0E 00 00 10` | – | `STAT_KUEHLW_AUSL_TEMPERATUR_ADC_WERT`, `STAT_KUEHLW_AUSL_TEMPERATUR_ADC_EINH` | Kuehlw_ausl_temperatur ueber ADC-Kanal lesen |
| `STATUS_KLOPF_ADC1` ¹ | `12 09 0B 02 0E 00 00 17` | – | `STAT_KLOPF_ADC1_WERT`, `STAT_KLOPF_ADC1_EINH` | ADC Spannung Klopfsensor 1 |
| `STATUS_KLOPF_ADC2` ¹ | `12 09 0B 02 0E 00 00 18` | – | `STAT_KLOPF_ADC2_WERT`, `STAT_KLOPF_ADC2_EINH` | ADC Spannung Klopfsensor 2 |
| `STATUS_L_SONDE_H` ¹ | `12 09 0B 02 0E 00 00 19` | – | `STAT_L_SONDE_H_WERT`, `STAT_L_SONDE_H_EINH` | Lambdasondenspannung Nachkatsonde 1 |
| `STATUS_LS_NKAT_SIGNAL_1` | `12 09 0B 02 0E 00 00 19` | – | `STAT_LS_NKAT_SIGNAL_1_WERT`, `STAT_LS_NKAT_SIGNAL_1_EINH` | Lambdasondenspannung Nachkatsonde 1 |
| `STATUS_L_SONDE_2_H` ¹ | `12 09 0B 02 0E 00 00 1A` | – | `STAT_L_SONDE_2_H_WERT`, `STAT_L_SONDE_2_H_EINH` | Lambdasondenspannung Nachkatsonde 2 |
| `STATUS_LS_NKAT_SIGNAL_2` | `12 09 0B 02 0E 00 00 1A` | – | `STAT_LS_NKAT_SIGNAL_2_WERT`, `STAT_LS_NKAT_SIGNAL_2_EINH` | Lambdasondenspannung Nachkatsonde 2 |
| `STATUS_MOTORDREHZAHL` ¹ | `12 05 0B 03` | – | `STAT_MOTORDREHZAHL_WERT`, `STAT_MOTORDREHZAHL_EINH` | Motordrehzahl auslesen |
| `STATUS_GESCHWINDIGKEIT` ¹ | `12 05 0B 03` | – | `STAT_GESCHWINDIGKEIT_WERT`, `STAT_GESCHWINDIGKEIT_EINH` | Geschwindigkeit auslesen |
| `STATUS_PWG_WINKEL` ¹ | `12 05 0B 03` | – | `STAT_PWG_WINKEL_WERT`, `STAT_PWG_WINKEL_EINH` |  |
| `STATUS_DKP_WINKEL` ¹ | `12 05 0B 03` | – | `STAT_DKP_WINKEL_WERT`, `STAT_DKP_WINKEL_ROHWERT1`, `STAT_DKP_WINKEL_ROHWERT2`, `STAT_DKP_WINKEL_EINH` | Drosselklappenwinkel auslesen |
| `STATUS_LMM_MASSE` ¹ | `12 05 0B 03` | – | `STAT_LMM_MASSE_WERT`, `STAT_LMM_MASSE_EINH` | Auslesen Luftmasse kg/h |
| `STATUS_LMM` | `12 05 0B 03` | – | `STAT_LMM_WERT`, `STAT_LMM_EINH` | Auslesen Luftmasse kg/h |
| `STATUS_LL_LUFTBEDARF` | `12 05 0B 03` | – | `STAT_LL_LUFTBEDARF_WERT`, `STAT_LL_LUFTBEDARF_EINH` | Auslesen Luftmasse kg/h |
| `STATUS_AN_LUFTTEMPERATUR_MWB` | `12 05 0B 03` | – | `STAT_AN_LUFTTEMPERATUR_MWB_WERT`, `STAT_AN_LUFTTEMPERATUR_MWB_EINH` | Ansauglufttemperatur auslesen |
| `STATUS_AN_LUFTTEMPERATUR` ¹ | `12 05 0B 03` | – | `STAT_AN_LUFTTEMPERATUR_WERT`, `STAT_AN_LUFTTEMPERATUR_EINH` | Ansauglufttemperatur auslesen |
| `STATUS_MOTORTEMPERATUR_MWB` | `12 05 0B 03` | – | `STAT_MOTORTEMPERATUR_MWB_WERT`, `STAT_MOTORTEMPERATUR_MWB_EINH` | Motortemperatur auslesen ueber MWB |
| `STATUS_MOTORTEMPERATUR` ¹ | `12 05 0B 03` | – | `STAT_MOTORTEMPERATUR_WERT`, `STAT_MOTORTEMPERATUR_EINH` | Motortemperatur auslesen |
| `STATUS_OEL_TEMPERATUR_MWB` | `12 05 0B 03` | – | `STAT_OEL_TEMPERATUR_MWB_WERT`, `STAT_OEL_TEMPERATUR_MWB_EINH` | Oeltemperatur auslesen |
| `STATUS_OEL_TEMPERATUR` ¹ | `12 05 0B 03` | – | `STAT_OEL_TEMPERATUR_WERT`, `STAT_OEL_TEMPERATUR_EINH` | Oeltemperatur auslesen |
| `STATUS_KUEHLW_AUSL_TEMPERATUR_MWB` | `12 04 00`<br>`12 09 06 00 04 03 F0 xx`<br>`12 05 0B 03` | – | `STAT_KUEHLW_AUSL_TEMPERATUR_MWB_WERT`, `STAT_KUEHLW_AUSL_TEMPERATUR_MWB_EINH` | Kuehlwasserauslasstemperatur auslesen |
| `STATUS_KUEHLW_AUSL_TEMPERATUR` ¹ | `12 04 00`<br>`12 09 06 00 04 03 F0 xx`<br>`12 05 0B 03` | – | `STAT_KUEHLW_AUSL_TEMPERATUR_WERT`, `STAT_KUEHLW_AUSL_TEMPERATUR_EINH` | Kuehlwasserauslasstemperatur auslesen |
| `STATUS_ZUENDWINKEL` ¹ | `12 05 0B 03` | – | `STAT_ZUENDWINKEL_WERT`, `STAT_ZUENDWINKEL_EINH` | Zuendwinkel auslesen |
| `STATUS_EINSPRITZZEIT` ¹ | `12 05 0B 03` | – | `STAT_EINSPRITZZEIT_WERT`, `STAT_EINSPRITZZEIT_EINH` | Auslesen der Einspritzzeit pro Umdrehung |
| `STATUS_LL_INTEGRATOR` ¹ | `12 05 0B 03` | – | `STAT_LL_INTEGRATOR_WERT`, `STAT_LL_INTEGRATOR_EINH` | Auslesen des Leerlaufintegrators |
| `STATUS_LL_STELLER_TV` ¹ | `12 05 0B 03` | – | `STAT_LL_STELLER_TV_WERT`, `STAT_LL_STELLER_TV_EINH` | Tastverhaeltnis Ansteuerung  LL-Steller auslesen |
| `STATUS_VANOS_NW_LAGE_EINLASS` ¹ | `12 05 0B 03` | – | `STAT_VANOS_NW_LAGE_EINLASS_IST_WERT`, `STAT_VANOS_NW_LAGE_EINLASS_EINH` | Auslesen  Einlassvanos Istlage |
| `STATUS_VANOS_NW_LAGE_AUSLASS` ¹ | `12 05 0B 03` | – | `STAT_VANOS_NW_LAGE_AUSLASS_IST_WERT`, `STAT_VANOS_NW_LAGE_AUSLASS_EINH` | Auslesen  AUSlassvanos Istlage |
| `STATUS_KL15` | `12 05 0B 03` | – | `STAT_KL15_WERT`, `STAT_KL15_EINH` | Batteriespannung KL15 auslesen |
| `STATUS_LAMBDA_INTEGRATOR_1` | `12 05 0B 03` | – | `STAT_LAMBDA_INTEGRATOR_1_WERT`, `STAT_LAMBDA_INTEGRATOR_1_EINH` | Lambdaregler  BANK 1 auslesen |
| `STATUS_INT` ¹ | `12 05 0B 03` | – | `STAT_INT_WERT`, `STAT_INT_EINH` | Lambdaregler  BANK 1 auslesen |
| `STATUS_LAMBDA_INTEGRATOR_2` | `12 05 0B 03` | – | `STAT_LAMBDA_INTEGRATOR_2_WERT`, `STAT_LAMBDA_INTEGRATOR_2_EINH` | Lambdaregelfaktor Bank 2 auslesen |
| `STATUS_INT_2` ¹ | `12 05 0B 03` | – | `STAT_INT_2_WERT`, `STAT_INT_2_EINH` | Lambdaregelfaktor Bank 2 auslesen |
| `STATUS_LS_VKAT_HEIZUNG_TV_1` ¹ | `12 05 0B 03` | – | `STAT_LS_VKAT_HEIZUNG_TV_1_WERT`, `STAT_LS_VKAT_HEIZUNG_TV_1_EINH` | Tastverhaeltnis Ansteuerung Lambdasondenheizung VKAT Bank 1 auslesen |
| `STATUS_LS_VKAT_HEIZUNG_TV_2` ¹ | `12 05 0B 03` | – | `STAT_LS_VKAT_HEIZUNG_TV_2_WERT`, `STAT_LS_VKAT_HEIZUNG_TV_2_EINH` | Tastverhaeltnis Ansteuerung Lambdasondenheizung VKAT Bank 2 auslesen |
| `STATUS_LS_NKAT_HEIZUNG_TV_1` ¹ | `12 05 0B 03` | – | `STAT_LS_NKAT_HEIZUNG_TV_1_WERT`, `STAT_LS_NKAT_HEIZUNG_TV_1_EINH` | Tastverhaeltnis Ansteuerung Lambdasondenheizung NKAT Bank 1 auslesen |
| `STATUS_LS_NKAT_HEIZUNG_TV_2` ¹ | `12 05 0B 03` | – | `STAT_LS_NKAT_HEIZUNG_TV_2_WERT`, `STAT_LS_NKAT_HEIZUNG_TV_2_EINH` | Tastverhaeltnis Ansteuerung Lambdasondenheizung  NKAT Bank 2 auslesen |
| `STATUS_LAST` | `12 05 0B 03` | – | `STAT_LAST_WERT`, `STAT_LAST_EINH` | Last mg/Hub auslesen |
| `STATUS_K_MW_2` | `12 05 0B 03` | – | `STAT_K_MW_2_WERT`, `STAT_K_MW_2_EINH` | Wert Ubat auslesen |
| `STATUS_K_MW_5` | `12 05 0B 03` | – | `STAT_K_MW_5_WERT`, `STAT_K_MW_5_EINH` | Wert Ubat auslesen |
| `STATUS_DREHZAHL_E_LUEFTER_VON_AC` | `12 05 0B 03` | – | `STAT_DREHZAHL_E_LUEFTER_VON_AC_WERT`, `STAT_DREHZAHL_E_LUEFTER_VON_AC_EINH` | Auslesen der Drehzahlstufe E-Luefter, Anforderung durch Klimaanlage, 1-15 |
| `STATUS_LUFTDRUCK` | `12 05 0B 03` | – | `STAT_LUFTDRUCK_WERT`, `STAT_LUFTDRUCK_EINH` | Auslesen des Luftdrucks |
| `STATUS_UBATT` ¹ | `12 05 0B 03` | – | `STAT_UBATT_WERT`, `STAT_UBATT_EINH` | Batteriespannung nach HR auslesen |
| `STATUS_MESSWERTEBLOCK` | `12 05 0B 03` | – | `STAT_MOTORDREHZAHL_MWB_WERT`, `STAT_MOTORDREHZAHL_MWB_EINH`, `STAT_GESCHWINDIGKEIT_MWB_WERT`, `STAT_GESCHWINDIGKEIT_MWB_EINH` +52 more | Messwerteblock auslesen |
| `STATUS_DIGITAL` ¹ | `12 05 0B 04` | – | `STAT_KO_EIN`, `STAT_AC_EIN`, `STAT_FGR_EIN`, `STAT_KUP_EIN` +43 more | Status Schalteingaenge |
| `STATUS_FGR_ABSCHALTUNG` | `12 05 0B 05` | – | `STAT_ENDSTUFE_DK`, `STAT_TIMEOUT_ASC`, `STAT_VS_SIGNAL`, `STAT_TPS_FEHLER` +22 more | Status Abschaltbedingungen FGR |
| `STATUS_VANOS_NW_LAGE_IST_SOLL_REF_EINLASS` ¹ | `12 05 0B 90` | – | `STAT_VANOS_NW_LAGE_EINLASS_IST_WERT`, `STAT_VANOS_NW_LAGE_EINLASS_SOLL_WERT`, `STAT_VANOS_NW_LAGE_EINLASS_REF_WERT`, `STAT_VANOS_NW_LAGE_IST_SOLL_REF_EINLASS_EINH` | Auslesen  Einlassvanos Ist-, Soll-, Ref-lage |
| `STATUS_VANOS_NW_FLANKENADAPTION` ¹ | `12 05 0B 90` | – | `STAT_VANOS_NW_FLANKENADAPTION_EINLASS_WERT`, `STAT_VANOS_NW_FLANKENADAPTION_AUSLASS_WERT`, `STAT_VANOS_NW_FLANKENADAPTION_EINH` | Auslesen  VANOS Nockenwellen-Flankenadaption |
| `STATUS_VANOS_NW_ROHWERT` | `12 05 0B 90` | – | `STAT_VANOS_NW_ROHWERT_EINLASS_WERT`, `STAT_VANOS_NW_ROHWERT_AUSLASS_WERT`, `STAT_VANOS_NW_ROHWERT_EINH` | Auslesen  VANOS Nockenwellen-Rohwert |
| `STATUS_VANOS_NW_LAGE_IST_SOLL_REF_AUSLASS` ¹ | `12 05 0B 90` | – | `STAT_VANOS_NW_LAGE_AUSLASS_IST_WERT`, `STAT_VANOS_NW_LAGE_AUSLASS_SOLL_WERT`, `STAT_VANOS_NW_LAGE_AUSLASS_REF_WERT`, `STAT_VANOS_NW_LAGE_IST_SOLL_REF_AUSLASS_EINH` | Auslesen  Auslassvanos Ist-, Soll-, Ref-lage |
| `STATUS_ADD` | `12 05 0B 91` | – | `STAT_ADD_WERT`, `STAT_ADD_EINH` | Adaption Gemisch additiv auslesen Bank1 |
| `STATUS_LAMBDA_ADD_1` ¹ | `12 05 0B 91` | – | `STAT_LAMBDA_ADD_1_WERT`, `STAT_LAMBDA_ADD_1_EINH` | Adaption Gemisch additiv auslesen Bank1 |
| `STATUS_MUL` | `12 05 0B 91` | – | `STAT_MUL_WERT`, `STAT_MUL_EINH` | Adaption Gemisch multiplikativ auslesen Bank1 |
| `STATUS_LAMBDA_MUL_1` ¹ | `12 05 0B 91` | – | `STAT_LAMBDA_MUL_1_WERT`, `STAT_LAMBDA_MUL_1_EINH` | Adaption Gemisch multiplikativ auslesen Bank1 |
| `STATUS_ADD_2` | `12 05 0B 91` | – | `STAT_ADD_2_WERT`, `STAT_ADD_2_EINH` | Adaption Gemisch additiv auslesen Bank2 |
| `STATUS_LAMBDA_ADD_2` ¹ | `12 05 0B 91` | – | `STAT_LAMBDA_ADD_2_WERT`, `STAT_LAMBDA_ADD_2_EINH` | Adaption Gemisch additiv auslesen Bank2 |
| `STATUS_MUL_2` | `12 05 0B 91` | – | `STAT_MUL_2_WERT`, `STAT_MUL_2_EINH` | Adaption Gemisch multiplikativ auslesen Bank2 |
| `STATUS_LAMBDA_MUL_2` ¹ | `12 05 0B 91` | – | `STAT_LAMBDA_MUL_2_WERT`, `STAT_LAMBDA_MUL_2_EINH` | Adaption Gemisch multiplikativ auslesen Bank2 |
| `STATUS_ADAP_AKTIV` | `12 05 0B 91` | – | `STAT_ADAP_B1_AKTIV_WERT`, `STAT_ADAP_B2_AKTIV_WERT` | Adaption Gemisch multiplikativ auslesen Bank2 |
| `STATUS_LL_ADAPTION` | `12 05 0B 92` | – | `STAT_LL_ADAPTION_WERT`, `STAT_LL_ADAPTION_EINH` | LL-Adaption ohne FS auslesen |
| `STATUS_LL_FS_ADAPTION` | `12 05 0B 92` | – | `STAT_LL_FS_ADAPTION_WERT`, `STAT_LL_FS_ADAPTION_EINH` | LL-Adaption mit FS auslesen |
| `STATUS_LL_KK_ADAPTION` | `12 05 0B 92` | – | `STAT_LL_KK_ADAPTION_WERT`, `STAT_LL_KK_ADAPTION_EINH` | LL-Adaption mit KK auslesen |
| `STATUS_PWG1_WINKEL` ¹ | `12 05 0B 92` | – | `STAT_PWG1_WINKEL_WERT`, `STAT_PWG1_WINKEL_EINH` |  |
| `STATUS_PWG2_WINKEL` | `12 05 0B 92` | – | `STAT_PWG2_WINKEL_WERT`, `STAT_PWG2_WINKEL_EINH` |  |
| `STATUS_DK1_WINKEL` | `12 05 0B 92` | – | `STAT_DK1_WINKEL_WERT`, `STAT_DK1_WINKEL_EINH` |  |
| `STATUS_DK2_WINKEL` | `12 05 0B 92` | – | `STAT_DK2_WINKEL_WERT`, `STAT_DK2_WINKEL_EINH` |  |
| `STATUS_DK_ADAP_UMA_MECH` | `12 05 0B 92` | – | `STAT_DK_ADAP_UMA_MECH1_WERT`, `STAT_DK_ADAP_UMA_MECH1_EINH`, `STAT_DK_ADAP_UMA_MECH2_WERT`, `STAT_DK_ADAP_UMA_MECH2_EINH` |  |
| `STATUS_DK_ADAP_UMA_EL` | `12 05 0B 92` | – | `STAT_DK_ADAP_UMA_EL1_WERT`, `STAT_DK_ADAP_UMA_EL1_EINH`, `STAT_DK_ADAP_UMA_EL2_WERT`, `STAT_DK_ADAP_UMA_EL2_EINH` |  |
| `STATUS_DK_ADAP_LIH` | `12 05 0B 92` | – | `STAT_DK_ADAP_LIH1_WERT`, `STAT_DK_ADAP_LIH1_EINH`, `STAT_DK_ADAP_LIH2_WERT`, `STAT_DK_ADAP_LIH2_EINH` |  |
| `STATUS_DK_ADAP_BEDARF` | `12 05 0B 92` | – | `STAT_DK_ADAP_BEDARF_TEXT` | Bit Drosselklappenadaptionsbedarf auslesen |
| `STATUS_KR` | `12 05 0B 93` | – | `STAT_KR_ADAP_WERT`, `STAT_KR_ADAP_EINH` | KR_Aadaption auslesen |
| `STATUS_FREIGABEZAEHLER_DMTL` | `12 05 0B 97` | – | `STAT_FREIGABEZAEHLER_DMTL_WERT` | Freigabezaehler DMTL auslesen |
| `STATUS_MESS_ABBRUCH_DMTL` | `12 05 0B 97` | – | `STAT_MESS_ABBRUCH_DMTL_WERT` | Anzahl der abgebr. Messungen wegen delta I auslesen |
| `STATUS_GROBLECKMESSUNG_DMTL` | `12 05 0B 97` | – | `STAT_GROBLECKMESSUNG_DMTL_WERT` | Anzahl der durchgefuehrten Grobleckmessungen auslesen |
| `STATUS_FEINLECKMESSUNG_DMTL` | `12 05 0B 97` | – | `STAT_FEINLECKMESSUNG_DMTL_WERT` | Anzahl der durchgefuehrten Feinleckmessungen auslesen |
| `STATUS_DMTL_EOL` ¹ | `12 05 0B 97` | – | `STAT_DMTL_EOL_WERT`, `STAT_SYSTEMCHECK_STATE_DMTL_TEXT` | Status Fkt.-Test Tankleckage mittels DMTL auslesen |
| `STATUS_FUSSHEBELFEHLBETAETIGUNG` | `12 05 0B 98` | – | `STAT_FUSSHEBELFEHLBETAETIGUNG_WERT`, `STAT_FUSSHEBELFEHLBETAETIGUNG_KM_MAX_WERT`, `STAT_FUSSHEBELFEHLBETAETIGUNG_KM_MAX_EINH` | Fusshebelfehlbedienung auslesen |
| `STATUS_DIAGNOSEWERTE_KAT_LS_SEK` | `12 05 0B 99` | – | `STAT_DIAGNOSEWERTE_KAT_BANK1_WERT`, `STAT_DIAGNOSEWERTE_KAT_BANK2_WERT`, `STAT_DIAGNOSEWERTE_REGELFREQUENZ_FETT_B1_WERT`, `STAT_DIAGNOSEWERTE_REGELFREQUENZ_FETT_B2_WERT` +7 more | Diagnosewerte Kat, LS, SEK auslesen |
| `STATUS_DIGITAL_OBDII` | `12 05 0B A3` | – | `STAT_MIL`, `ANZAHL_MIL`, `STAT_UBW_KOMP`, `STAT_UBW_KVS` +13 more | Status Readiness |
| `STATUS_KM_MIL` | `12 05 0B A3` | – | `STAT_KM_MIL_WERT`, `STAT_KM_MIL_EINH` | Kilometer seit MIL auslesen |
| `STATUS_GEBERRAD_ADAPTION` | `12 05 0B 04` | – | `STAT_GEBERRAD_ADAPTION_WERT`, `STAT_GEBERRAD_ADAPTION_EINH` | Geberradadaption |

### System checks (37)

| Job | Request | Arguments | Results | SGBD comment |
|---|---|---|---|---|
| `STATUS_SYSTEMCHECK_TEV` | `12 05 2B 01` | – | `STAT_SYSTEMCHECK_TEV`, `STAT_SYSTEMCHECK_TEV_ANZ_FKT_CHECKS_WERT`, `STAT_SYSTEMCHECK_TEV_ANZ_TV_FKT_CHECKS_WERT` | Systemcheck Tankentlueftungssystem Leckdiagnose lesen |
| `STATUS_SYSTEMCHECK_SEK_LUFT_SAF` | `12 05 2B 02` | – | `STAT_SYSTEMCHECK_SEK_LUFT_SAF_DIAG_MAX_WERT`, `STAT_SYSTEMCHECK_SEK_LUFT_SAF_DIAG_MAX_EINH`, `STAT_SYSTEMCHECK_SEK_LUFT_SAF_DIAG_MIN_WERT`, `STAT_SYSTEMCHECK_SEK_LUFT_SAF_DIAG_MIN_EINH` +1 more | Systemcheck  Sekundaerluft lesen mit SAF |
| `STATUS_SYSTEMCHECK_SEK_LUFT` | `12 05 2B 02` | – | `STAT_SYSTEMCHECK_SEK_LUFT_BANK_1_WERT`, `STAT_SYSTEMCHECK_SEK_LUFT_BANK_2_WERT`, `STAT_SYSTEMCHECK_SEK_LUFT_FLAG_WERT` | Systemcheck  Sekundaerluft lesen mit SAF |
| `LESEN_SYSTEMCHECK_SEK_LUFT` ¹ | `12 05 2B 02` | – | `LESEN_SYSTEMCHECK_SEK_LUFT_BANK_1_WERT`, `LESEN_SYSTEMCHECK_SEK_LUFT_BANK_2_WERT`, `LESEN_SYSTEMCHECK_SEK_LUFT_FLAG` | Systemcheck  Sekundaerluft lesen |
| `STATUS_SYSTEMCHECK_DMTL` ¹ | `12 04 00`<br>`12 05 2B 03` | – | `STAT_SYSTEMCHECK_STATE_DMTL_TEXT`, `STAT_SYSTEMCHECK_REF_STROM_DMTL_WERT`, `STAT_SYSTEMCHECK_REF_STROM_DMTL_EINH`, `STAT_SYSTEMCHECK_GROB_STROM_DMTL_WERT` +3 more | Systemcheck  Leckdiagnose mittels DMTL |
| `LESEN_SYSTEMCHECK_TANK_LECK` | `12 04 00`<br>`12 05 2B 03` | – | `LESEN_SYSTEMCHECK_DMTL_STATUS`, `LESEN_SYSTEMCHECK_TANK_LECK_STATUS`, `LESEN_SYSTEMCHECK_TANK_LECK_AKTIV_WERT`, `LESEN_SYSTEMCHECK_TANK_LECK_PER_WERT` +1 more | Ergebnis Funktionsueberpruefung DMTL abrufen |
| `LESEN_SYSTEMCHECK_DMTL` | `12 04 00`<br>`12 05 2B 03` | – | `LESEN_SYSTEMCHECK_DMTL_TEXT`, `LESEN_SYSTEMCHECK_DMTL_STATUS`, `LESEN_SYSTEMCHECK_DMTL_WERT`, `LESEN_SYSTEMCHECK_DMTL_AKTIV_WERT` | Ergebnis Funktionsueberpruefung DMTL abrufen |
| `STATUS_SYSTEMCHECK_SONDENHEIZUNG` ¹ | `12 05 2B 04` | – | `STAT_SYSTEMCHECK_SONDENHEIZUNG`, `STAT_SYSTEMCHECK_SONDENHEIZUNG_ULS_MIN_BANK1_WERT`, `STAT_SYSTEMCHECK_SONDENHEIZUNG_ULS_MAX_BANK1_WERT`, `STAT_SYSTEMCHECK_SONDENHEIZUNG_ULS_MIN_BANK2_WERT` +7 more | Systemcheck Lambdasondenheizung lesen |
| `STATUS_SYSTEMCHECK_LAUFUNRUHE` ¹ | `12 05 2B 05` | – | `STAT_SYSTEMCHECK_LAUFUNRUHE`, `STAT_SYSTEMCHECK_LAUFUNRUHE_ZYL1_WERT`, `STAT_SYSTEMCHECK_LAUFUNRUHE_ZYL5_WERT`, `STAT_SYSTEMCHECK_LAUFUNRUHE_ZYL3_WERT` +9 more | Systemcheck Laufunruhe lesen |
| `LESEN_SYSTEMCHECK_LAUFUNRUHE` | `12 05 2B 05` | – | `LESEN_SYSTEMCHECK_LAUFUNRUHE_ZYL1_WERT`, `LESEN_SYSTEMCHECK_LAUFUNRUHE_ZYL2_WERT`, `LESEN_SYSTEMCHECK_LAUFUNRUHE_ZYL3_WERT`, `LESEN_SYSTEMCHECK_LAUFUNRUHE_ZYL4_WERT` +2 more | Laufunruhe lesen |
| `STATUS_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN` | `12 05 2B 06` | – | `STAT_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN`, `STAT_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN_DIAG`, `STAT_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN_DIAG_TEXT`, `STAT_SYSTEMCHECK_URLS_FETT_BANK1_WERT` +10 more | Systemcheck fuer vertauschte Lambdasonden f. Bandende und Werkstatt lesen |
| `STATUS_SYSTEMCHECK_SEK_LUFT_PUMPE` | `12 05 2B 81` | – | `STAT_SYSTEMCHECK_SEK_LUFT_MASSE_WERT`, `STAT_SYSTEMCHECK_SEK_LUFT_MASSE_EINH` | Systemcheck  Sekundaerluft lesen |
| `STATUS_SYSTEMCHECK_KENNFELDTHERMOSTAT` | `12 05 2B 83`<br>`12 05 0B 03` | – | `STAT_SYSTEMCHECK_KENNFELDTHERMOSTAT_TCO_WERT`, `STAT_SYSTEMCHECK_KENNFELDTHERMOSTAT_TCO_EINH`, `STAT_SYSTEMCHECK_KENNFELDTHERMOSTAT_WERT`, `STAT_SYSTEMCHECK_KENNFELDTHERMOSTAT_EINH` | Systemcheck  Kennfeldthermostat lesen |
| `STATUS_SYSTEMCHECK_DMTL_MOTOR` | `12 05 2B 86`<br>`12 05 2B 03` | – | `STAT_SYSTEMCHECK_DMTL_MOTOR_WERT`, `STAT_SYSTEMCHECK_DMTL_MOTOR_EINH` | Systemcheck  DMTL lesen |
| `STATUS_SYSTEMCHECK_DK_WINKEL` | `12 05 2B 95` | – | `STAT_SYSTEMCHECK_DK_WINKEL_WERT`, `STAT_SYSTEMCHECK_DK_WINKEL_EINH` | Systemcheck  Drosselklappenwinkel lesen |
| `STATUS_SYSTEMCHECK_LSH_VKAT_BANK1` | `12 05 2B 9A`<br>`12 05 2B 04` | – | `STAT_SYSTEMCHECK_LSH_VKAT_BANK1_WERT`, `STAT_SYSTEMCHECK_LSH_VKAT_BANK1_EINH` | Systemcheck  LSH VKAT Bank1 |
| `STATUS_SYSTEMCHECK_LSH_VKAT_BANK2` | `12 05 2B 9B`<br>`12 05 2B 04` | – | `STAT_SYSTEMCHECK_LSH_VKAT_BANK2_WERT`, `STAT_SYSTEMCHECK_LSH_VKAT_BANK2_EINH` | Systemcheck  LSH VKAT Bank2 |
| `STATUS_SYSTEMCHECK_LSH_NKAT_BANK1` | `12 05 2B 9C`<br>`12 05 2B 04` | – | `STAT_SYSTEMCHECK_LSH_NKAT_BANK1_WERT`, `STAT_SYSTEMCHECK_LSH_NKAT_BANK1_EINH` | Systemcheck  LSH NKAT Bank1 |
| `STATUS_SYSTEMCHECK_LSH_NKAT_BANK2` | `12 05 2B 9D`<br>`12 05 2B 04` | – | `STAT_SYSTEMCHECK_LSH_NKAT_BANK2_WERT`, `STAT_SYSTEMCHECK_LSH_NKAT_BANK2_EINH` | Systemcheck  LSH NKAT Bank2 |
| `STATUS_VERSTELLZEIT_MESS_VANOS_E` ¹ | `12 05 2B A0` | – | `STAT_VERSTELLZEIT_MESS_VANOS_E_STAT`, `STAT_VERSTELLZEIT_MESS_VANOS_E_TEXT`, `STAT_VERSTELLZEIT_MESS_VANOS_E_FR_WERT`, `STAT_VERSTELLZEIT_MESS_VANOS_E_SP_WERT` +1 more | Verstellzeitmessung Nockenwelle Einlass |
| `STATUS_VERSTELLZEIT_MESS_VANOS_A` ¹ | `12 05 2B A1` | – | `STAT_VERSTELLZEIT_MESS_VANOS_A_STAT`, `STAT_VERSTELLZEIT_MESS_VANOS_A_TEXT`, `STAT_VERSTELLZEIT_MESS_VANOS_A_FR_WERT`, `STAT_VERSTELLZEIT_MESS_VANOS_A_SP_WERT` +1 more | Verstellzeitmessung Nockenwelle Auslass |
| `STATUS_DICHTHEIT_MESS_VANOS_E` ¹ | `12 05 2B A2` | – | `STAT_DICHTHEIT_MESS_VANOS_E_STAT`, `STAT_DICHTHEIT_MESS_VANOS_E_DELTA_WERT`, `STAT_DICHTHEIT_MESS_VANOS_E_EINH` | Dichtheitsmessung  Nockenwelle Einlass |
| `STATUS_DICHTHEIT_MESS_VANOS_A` ¹ | `12 05 2B A3` | – | `STAT_DICHTHEIT_MESS_VANOS_A_STAT`, `STAT_DICHTHEIT_MESS_VANOS_A_DELTA_WERT`, `STAT_DICHTHEIT_MESS_VANOS_A_EINH` | Dichtheitsmessung  Nockenwelle Auslass |
| `STATUS_SYSTEMCHECK_NWG_IST_EINLASS` | `12 05 2B A4`<br>`12 05 0B 03` | – | `STAT_SYSTEMCHECK_NWG_IST_EINLASS_WERT`, `STAT_SYSTEMCHECK_NWG_IST_EINLASS_EINH` | Systemcheck  Istwert Nockenwellengeber Einlass |
| `STATUS_SYSTEMCHECK_NWG_IST_AUSLASS` | `12 05 2B A5`<br>`12 05 0B 03` | – | `STAT_SYSTEMCHECK_NWG_IST_AUSLASS_WERT`, `STAT_SYSTEMCHECK_NWG_IST_AUSLASS_EINH` | Systemcheck  Istwert Nockenwellengeber Auslass |
| `STATUS_SYSTEMCHECK_SEK_LUFT_VENTIL` | `12 05 2B BA`<br>`12 05 2B 81` | – | `STAT_SYSTEMCHECK_SEK_LUFTMASSE_WERT`, `STAT_SYSTEMCHECK_SEK_LUFTMASSE_EINH` | Systemcheck  Sekundaerluftventil lesen |
| `START_SYSTEMCHECK_TEV_FUNC` ¹ | `12 05 22 01` | – | `START_SYSTEMCHECK_TEV_FUNC_STATUS` | Systemcheck TEV Functionalcheck starten |
| `LESEN_SYSTEMCHECK_TEV_FUNC` ¹ | `12 05 2B 01` | – | `LESEN_SYSTEMCHECK_TEV_WERT`, `STAT_SYSTEMCHECK_TEV`, `STAT_SYSTEMCHECK_TEV_ANZ_FKT_CHECKS_WERT`, `STAT_SYSTEMCHECK_TEV_ANZ_TV_FKT_CHECKS_WERT` | Systemcheck Tankentlueftungssystem Leckdiagnose lesen |
| `START_SYSTEMCHECK_SEK_LUFT` ¹ | `12 05 22 02` | – | `START_SYSTEMCHECK_SEK_LUFT_STATUS` | Systemcheck  Sekundaerluft starten |
| `STOP_SYSTEMCHECK_SEK_LUFT` ¹ | `12 05 23 02` | – | – | Systemcheck Sekundaerluft stoppen |
| `START_SYSTEMCHECK_TANK_LECK` ¹ | `12 05 22 03` | – | `START_SYSTEMCHECK_TANK_LECK_STATUS`, `START_SYSTEMCHECK_DMTL_STATUS` | Systemcheck Tankentlueftungssystem Leckdiagnose starten |
| `TEST_SYSTEMCHECK_DMTL` | `12 05 22 03` | – | `TEST_SYSTEMCHECK_DMTL_STATUS` | Systemcheck Tankentlueftungssystem Leckdiagnose starten |
| `START_SYSTEMCHECK_DMTL` | `12 05 22 03` | – | `START_SYSTEMCHECK_DMTL_STATUS` | Systemcheck Tankentlueftungssystem Leckdiagnose starten |
| `START_SYSTEMCHECK_DMTL_ECOS` | `12 04 00`<br>`12 05 23 03`<br>`12 06 41 0A xx`<br>`12 04 9F`<br>`12 05 22 03`<br>`12 05 2B 03` | – | `STAT_SYSTEMCHECK_DMTL`, `STAT_DMTL_ECOS` | Systemcheck Tankentlueftungssystem Leckdiagnose starten |
| `START_SYSTEMCHECK_SONDENHEIZUNG` ¹ | `12 05 22 04` | – | `START_SYSTEMCHECK_SONDENHEIZUNG_STATUS` | Systemcheck Lambdasondenheizung starten |
| `START_SYSTEMCHECK_LAUFUNRUHE` | `12 05 22 05` | – | `START_SYSTEMCHECK_LAUFUNRUHE_STATUS` | Systemcheck Laufunruhe starten |
| `START_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN` | `12 05 22 06` | – | `START_SYSTEMCHECK_VERTAUSCHT_LAMBDASONDEN_STATUS` | Systemcheck vertauschte Lambdasonden |

### Actuator tests (STEUERN_*) (51)

| Job | Request | Arguments | Results | SGBD comment |
|---|---|---|---|---|
| `STEUERN_SEK_PUMPE` ¹ | `12 06 22 81 xx` | `PUMPE_EIN_AUS` | – | Sekundaerluftpumpe ansteuern |
| `STEUERN_EV_SELEKTIV_AUSBLENDEN` | `12 06 22 82 xx` | `ZYLINDER_AUSWAHL` | – | EV selektiv ausblenden, Zylinder 1- 6 angeben |
| `STEUERN_EV_1_AUS` | `12 06 22 82 01` | – | – | EV 1 ausschalten |
| `STEUERN_EV_2_AUS` | `12 06 22 82 02` | – | – | EV 2 ausschalten |
| `STEUERN_EV_3_AUS` | `12 06 22 82 04` | – | – | EV 3 ausschalten |
| `STEUERN_EV_4_AUS` | `12 06 22 82 08` | – | – | EV 4 ausschalten |
| `STEUERN_EV_5_AUS` | `12 06 22 82 10` | – | – | EV 5 ausschalten |
| `STEUERN_EV_6_AUS` | `12 06 22 82 20` | – | – | EV 1 ausschalten |
| `STEUERN_KF_THERMOSTAT` ¹ | `12 06 22 83 xx` | `TASTVERHAELTNIS` | – | Kennfeldthermostat verstellen : Default= 80 % |
| `STEUERN_EKP` ¹ | `12 06 22 84 xx` | `PUMPE_EIN_AUS` | – | EKP-Relais ansteuern: Default Ein=0xFF , Aus=0x00 |
| `STEUERN_DMTL_MOTOR` | `12 06 22 86 xx` | `MOTOR_EIN_AUS` | – | DMTL-Motor ansteuern |
| `STEUERN_DMTL_VENTIL` | `12 06 22 87 xx` | `VENTIL_AUF_ZU` | – | DMTL-Ventil ansteuern |
| `STEUERN_DISA` ¹ | `12 06 22 88 xx` | `DISA_EIN_AUS` | – | Disa ansteuern : 0x00 = DISA Aus :  0xFF = DISA Ein |
| `STEUERN_DMTL_HEIZUNG` | `12 06 22 8B 00`<br>`12 06 22 8B FF` | `SCHALTEN` | – | Stellgliedansteuerung DMTL-Heizung |
| `STEUERN_ABGASKLAPPE` ¹ | `12 06 22 8A xx` | `AKL_AUF_ZU` | – | Abgasklappe ansteuern , 0x00 AKL = Zu , 0xFF AKL = Auf |
| `STEUERN_E_LUEFTER` ¹ | `12 06 22 8E xx` | `TASTVERHAELTNIS` | – | E-Luefter verstellen |
| `STEUERN_E_LUEFTER_ECOS` | `12 04 00`<br>`12 06 22 8E xx` | – | – | E-Luefter verstellen |
| `STEUERN_LL_DREHZAHL_VERSTELLEN` ¹ | `12 06 22 90 xx` | `DREHZAHL` | – | LL-Drehzahl verstellen,  512-1792 U/min |
| `STEUERN_MIL` ¹ | `12 06 22 91 xx` | `MIL_EIN_AUS` | – | Fehlerlampe MIL ansteuern : 0x00 MIL Aus : 0xFF MIL = Ein |
| `STEUERN_TEMP_ANZEIGE_KOMBI` ¹ | `12 07 22 92 xx xx` | `TEMPERATUR`, `UEBERTEMP_EIN_AUS` | – | Temperaturanzeige Kombi verstellen |
| `STEUERN_KO` ¹ | `12 06 22 94 xx` | `KOMPRESSOR_EIN_AUS` | – | Klimakompressorrelais ansteuern : Ein=0xff , Aus=0x00 |
| `STEUERN_DK_WINKEL` ¹ | `12 07 22 95 xx xx` | `WINKELVORGABE` | – | DK-Winkel  verstellen |
| `STEUERN_LS_HEIZUNG_VKAT_BANK1` | `12 06 22 9A xx` | `TASTVERHAELTNIS` | – | Lambdasondenheizung verstellen,  0 - 99 % |
| `STEUERN_LS_HEIZUNG_VKAT_BANK2` | `12 06 22 9B xx` | `TASTVERHAELTNIS` | – | Lambdasondenheizung verstellen,  0 - 99 % |
| `STEUERN_LS_HEIZUNG_NKAT_BANK1` | `12 06 22 9C xx` | `TASTVERHAELTNIS` | – | Lambdasondenheizung verstellen,  0 - 99 % |
| `STEUERN_LS_HEIZUNG_NKAT_BANK2` | `12 06 22 9D xx` | `TASTVERHAELTNIS` | – | Lambdasondenheizung verstellen,  0 - 99 % |
| `STEUERN_VANOS_E_VERSTELLZEIT` ¹ | `12 07 22 A0 xx xx`<br>`12 05 0B 90` | `POS1`, `POS2` | – | Verstellzeitmessung VANOS-E |
| `STEUERN_VANOS_A_VERSTELLZEIT` ¹ | `12 07 22 A1 xx xx`<br>`12 05 0B 90` | `POS1`, `POS2` | – | Verstellzeitmessung VANOS-A |
| `STEUERN_VANOS_E_DICHTHEIT` ¹ | `12 07 22 A2 xx xx`<br>`12 05 0B 90` | `POS`, `TIME` | – | Messung Dichtheit VANOS-Einlass |
| `STEUERN_VANOS_A_DICHTHEIT` ¹ | `12 07 22 A3 xx xx`<br>`12 05 0B 90` | `POS`, `TIME` | – | Messung Dichtheit VANOS-Auslass |
| `STEUERN_VANOS_E_SOLLWERT` ¹ | `12 06 22 A4 xx`<br>`12 05 0B 90` | `NW_SPREIZUNG` | – | Sollwert Vanos E vorgeben |
| `STEUERN_VANOS_A_SOLLWERT` ¹ | `12 06 22 A5 xx`<br>`12 05 0B 90` | `NW_SPREIZUNG` | – | Sollwert Vanos A vorgeben |
| `STEUERN_VANOS_E_VENTIL` ¹ | `12 06 22 A6 xx` | `TASTVERHAELTNIS` | – | Vanos E-Ventil ansteuern |
| `STEUERN_VANOS_A_VENTIL` ¹ | `12 06 22 A7 xx` | `TASTVERHAELTNIS` | – | Vanos A-Ventil ansteuern |
| `STEUERN_EV_1_ARG` | `12 07 22 B1 xx xx` | `ANSTEUERZEIT`, `PERIODENDAUER` | – | EV  1 ansteuern |
| `STEUERN_EV_2_ARG` | `12 07 22 B2 xx xx` | `ANSTEUERZEIT`, `PERIODENDAUER` | – | EV  2 ansteuern |
| `STEUERN_EV_3_ARG` | `12 07 22 B3 xx xx` | `ANSTEUERZEIT`, `PERIODENDAUER` | – | EV  3 ansteuern |
| `STEUERN_EV_4_ARG` | `12 07 22 B4 xx xx` | `ANSTEUERZEIT`, `PERIODENDAUER` | – | EV  4 ansteuern |
| `STEUERN_EV_5_ARG` | `12 07 22 B5 xx xx` | `ANSTEUERZEIT`, `PERIODENDAUER` | – | EV  5 ansteuern |
| `STEUERN_EV_6_ARG` | `12 07 22 B6 xx xx` | `ANSTEUERZEIT`, `PERIODENDAUER` | – | EV  6 ansteuern |
| `STEUERN_EV_1` ¹ | `12 07 22 B1 5D 0A` | – | – | EV  1 ansteuern |
| `STEUERN_EV_2` ¹ | `12 07 22 B2 5D 0A` | – | – | EV  2 ansteuern |
| `STEUERN_EV_3` ¹ | `12 07 22 B3 5D 0A` | – | – | EV  3 ansteuern |
| `STEUERN_EV_4` ¹ | `12 07 22 B4 5D 0A` | – | – | EV  4 ansteuern |
| `STEUERN_EV_5` ¹ | `12 07 22 B5 5D 0A` | – | – | EV  5 ansteuern |
| `STEUERN_EV_6` ¹ | `12 07 22 B6 5D 0A` | – | – | EV  6 ansteuern |
| `STEUERN_LL_STELLER` ¹ | `12 06 22 B7 xx` | `TASTVERHAELTNIS` | – | Leerlaufsteller ansteuern , 5-94% |
| `STEUERN_SEK_VENTIL` ¹ | `12 06 22 BA xx` | `VENTIL_AUF_ZU` | – | Sekundaerluftventil ansteuern, 0=inaktiv , 0xFF=aktiv |
| `STEUERN_TEV` ¹ | `12 06 22 BB xx` | `TASTVERHAELTNIS` | – | Tankentlueftungsventil  ansteuern |
| `STEUERN_DMTL_TEV` | `12 06 22 BB xx`<br>`12 06 22 87 xx`<br>`12 06 22 86 xx` | `TASTVERHAELTNIS` | – | TEV-, DMTL-Ventil u. DMTL-Motor  ansteuern |
| `STEUERN_LL_MANIPULATION` | `12 06 22 90 xx`<br>`12 05 0B 03` | `DREHZAHL` | `STAT_LL_MANIPULATION_WERT`, `STAT_LL_MANIPULATION_EINH` | LL-Drehzahl verstellen (512 bis 1792 U/min) und danach einlesen |

### Trim adjustments (10)

| Job | Request | Arguments | Results | SGBD comment |
|---|---|---|---|---|
| `CO_ABGLEICH_LESEN` | `12 05 40 01` | – | `STAT_CO_ABGLEICH_WERT` | CO-Abgleich lesen |
| `LL_ABGLEICH_LESEN` | `12 05 40 02` | – | `STAT_LL_ABGLEICH_WERT`, `STAT_LL_ABGLEICH_WERT_UMGER` | LL-Abgleich lesen |
| `VERBRAUCH_ABGLEICH_LESEN` | `12 05 40 0A` | – | `STAT_VERBRAUCH_ABGLEICH_WERT` | Korrekturfaktor Verbrauchsanzeige lesen |
| `CO_ABGLEICH_VERSTELLEN` | `12 06 41 01 xx` | `CO_ABGLEICH_VERSTELLEN_WERT` | – | CO-Drehzahl  verstellen |
| `LL_ABGLEICH_VERSTELLEN` | `12 06 41 02 xx` | `LL_ABGLEICH_VERSTELLEN_WERT` | – | LL-Drehzahl  verstellen |
| `VERBRAUCH_ABGLEICH_VERSTELLEN` | `12 06 41 0A xx` | `VERBRAUCH_ABGLEICH_VERSTELLEN_WERT` | – | Korr.-Faktor Verbrauchsanzeige verstellen |
| `VERBRAUCH_ABGLEICH_VERWERFEN` | `12 06 41 0A xx` | – | – | Korr.-Faktor Verbrauch verwerfen |
| `CO_ABGLEICH_PROGRAMMIEREN` | `12 05 42 01` | – | `CO_ABGLEICH_PROGRAMMIEREN_STATUS` | CO-Drehzahl Abgleich programmieren |
| `LL_ABGLEICH_PROGRAMMIEREN` | `12 05 42 02` | – | `LL_ABGLEICH_PROGRAMMIEREN_STATUS` | LL-Drehzahl Abgleich programmieren |
| `VERBRAUCH_ABGLEICH_PROGRAMMIEREN` | – | – | `VERBRAUCH_ABGLEICH_PROGRAMMIEREN_STATUS` | Globale Variable zuruecksetzen |

### Adaptation and counter resets (13)

| Job | Request | Arguments | Results | SGBD comment |
|---|---|---|---|---|
| `ADAPT_LOESCHEN` | `12 06 43 FF FF` | – | – | Adaptionen loeschen |
| `ADAPT_LAUFUNRUHE_LOESCHEN` ¹ | `12 06 43 80 00` | – | – | Adaption Laufunruhe loeschen |
| `ADAPT_SCHLIESSZEIT_LOESCHEN` ¹ | `12 06 43 40 00` | – | – | Adaption Laufunruhe loeschen |
| `ADAPT_LM_SENSOR_LOESCHEN` ¹ | `12 06 43 10 00` | – | – | Adaption LM-Hoehensensor loeschen |
| `ADAPT_DROSSELKLAPPE_LOESCHEN` ¹ | `12 06 43 08 00` | – | – | Adaption Drosselklappe loeschen |
| `ADAPT_LAMBDA_LOESCHEN` ¹ | `12 06 43 04 00` | – | – | Adaption Lambda loeschen |
| `ADAPT_LEERLAUF_LOESCHEN` ¹ | `12 06 43 02 00` | – | – | Adaption Leerlauffuellsteller loeschen |
| `ADAPT_KLOPFREGELUNG_LOESCHEN` ¹ | `12 06 43 01 00` | – | – | Adaption Klopfregelung loeschen |
| `ADAPT_VARIANTEN_LOESCHEN` ¹ | `12 06 43 00 01` | – | – | Adaption Varianten loeschen |
| `KW_GEBER_FEHLER_RUECKSETZEN` | `12 08 90 42 4D 57 xx`<br>`12 09 07 12 00 00 00 00`<br>`12 08 90 xx xx xx xx` | – | `STAT_SEED_KEY`, `Z_ZAHL`, `STAT_KW_GEBER_FEHLER_RUECKSETZEN_WERT`, `STAT_KW_GEBER_FEHLER_RUECKSETZEN_TEXT` | KW-Geber Fehler ruecksetzen |
| `FUSSHEBELFEHLBEDIENUNG_LOESCHEN` | `12 05 44 02` | – | – | Eintraege Fusshebelfehlbedienung loeschen |
| `ABSCHALTBEDINGUNG_FGR_LOESCHEN` | `12 05 44 03` | – | – | Eintraege Fusshebelfehlbedienung loeschen |
| `KW_GEBER_FEHLER_LESEN` | `12 09 06 00 xx xx xx xx` | – | – | RAM - Zellen KW-Fehleranalyse auslesen |

### EWS 3 (4)

| Job | Request | Arguments | Results | SGBD comment |
|---|---|---|---|---|
| `STATUS_PROG_STAT_EWS` | `12 05 0B 95` | – | `STAT_PROG_STAT_EWS_WERT`, `STAT_PROG_STAT_EWS_TEXT` | Status Schalteingaenge |
| `MEHRFACHSTARTWERTABGLEICH` | `12 09 07 27 00 00 00 00` | – | `STAT_MEHRFACHSTARTWERTABGLEICH_WERT`, `STAT_MEHRFACHSTARTWERTABGLEICH_TEXT` | Mehrfachstartwertabgleich des EWS in den Werken |
| `STEUERN_SYNC_MODE` ¹ | `12 05 6C 01` | `MODE` | `STEUERN_SYNC_MODE_STATUS`, `STEUERN_SYNC_MODE_TEXT` | Synchronisation EWS |
| `STATUS_SYNC_MODE` ¹ | `12 04 6D` | – | `STAT_SYNC_MODE_STATUS`, `STAT_SYNC_MODE_TEXT` | Status EWS auslesen |
