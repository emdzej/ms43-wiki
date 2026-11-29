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
