# Config Switches

31 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_conf_aj_maf` | constant | `0x70B16` | `0x0B16` | scalar | u8 le | `1.0*X` |  | Configuration switch - Anti jerk. 0/1  ✓ |
| `c_conf_bts` | constant | `0x70B17` | `0x0B17` | scalar | u8 le | `1.0*X` |  | Configuration switch - Brake test switch. 0/1  ✓ |
| `c_conf_can_cal` | constant | `0x70B18` | `0x0B18` | scalar | u8 le | `1.0*X` |  | Configuration switch - CAN-bus calibration. 0/1  ✓ |
| `c_conf_cat` | constant | `0x70B19` | `0x0B19` | scalar | u8 le | `1.0*X` |  | Configuration switch - Lambda sensor configuration.  0: Single bank with one pre-cat lambda sensor or cat-preparation (SA199) 1: Twin bank with two pre-cat lambda sensors or cat-preparation (SA199) and automatic learning of postcat sensors 2: Single bank with one precat lambda sensor and one post-cat lambda sensor 3: Twin bank with two pre-cat lambda sensors and one post-cat lambda sensors 4: Twin bank with two pre-cat lambda sensors and two post-cat lambda sensors  ✓ |
| `c_conf_cha_cdn_bat` | constant | `0x70B1A` | `0x0B1A` | scalar | u8 le | `1.0*X` |  | Configuration switch - Alternator current. 0/1/2/3  ✓ |
| `c_conf_cru_main_swi` | constant | `0x70B1B` | `0x0B1B` | scalar | u8 le | `1.0*X` |  | Configuration switch - Cruise control. 0/1  ✓ |
| `c_conf_dmtl` | constant | `0x70B1C` | `0x0B1C` | scalar | u8 le | `1.0*X` |  | Configuration switch - Diagnostic module tank leakage. 0/1  ✓ |
| `c_conf_ecf` | constant | `0x70B1D` | `0x0B1D` | scalar | u8 le | `1.0*X` |  | Configuration switch - Engine cooling fan. 0/1  ✓ |
| `c_conf_ef` | constant | `0x70B1E` | `0x0B1E` | scalar | u8 le | `1.0*X` |  | Configuration switch - Exhaust flap. 0/1  ✓ |
| `c_conf_eobd` | constant | `0x70B1F` | `0x0B1F` | scalar | u8 le | `1.0*X` |  | Configuration switch - E-OBD. 0/1  ✓ |
| `c_conf_lam_sav_diag` | constant | `0x70B20` | `0x0B20` | scalar | u8 le | `1.0*X` |  | Configuration switch - Lambda diagnostic of secondary air valve. 0/1  ✓ |
| `c_conf_mil` | constant | `0x70B21` | `0x0B21` | scalar | u8 le | `1.0*X` |  | Configuration switch - Malfunction indicator light. 0/1/2/3  ✓ |
| `c_conf_mil_eu2` | constant | `0x70B22` | `0x0B22` | scalar | u8 le | `1.0*X` |  | Configuration switch - Malfunction indicator light EU2. 0/1/2/3  ✓ |
| `c_conf_n_hys_puc` | constant | `0x70B23` | `0x0B23` | scalar | u8 le | `1.0*X` |  | Configuration switch - Engine speed hysteresis for fuel cut off. 0/1  ✓ |
| `c_conf_n_hys_puc_dri` | constant | `0x70B24` | `0x0B24` | scalar | u8 le | `1.0*X` |  | Configuration switch - Engine speed hysteresis for fuel cut off. Drive engaged. 0/1  ✓ |
| `c_conf_sap` | constant | `0x70B25` | `0x0B25` | scalar | u8 le | `1.0*X` |  | Configuration switch - Secondary air pump. 0/1/2/3  ✓ |
| `c_conf_sav_diag` | constant | `0x70B26` | `0x0B26` | scalar | u8 le | `1.0*X` |  | Configuration switch - Diagnostic of secondary air valve 0/1  ✓ |
| `c_conf_tco_ex` | constant | `0x70B27` | `0x0B27` | scalar | u8 le | `1.0*X` |  | Configuration switch - Radiator outlet temperature sensor 0/1  ✓ |
| `c_conf_teg` | constant | `0x70B28` | `0x0B28` | scalar | u8 le | `1.0*X` |  | Configuration switch - Exhaust gas temperature sensor. 0/1/2  ✓ |
| `c_conf_tipr_end` | constant | `0x70B29` | `0x0B29` | scalar | u8 le | `1.0*X` |  | Configuration switch - Pre injection. 0/1  ✓ |
| `c_conf_tq_lim_gear` | constant | `0x70B2A` | `0x0B2A` | scalar | u8 le | `1.0*X` |  | Configuration switch - Torque limitation in first gear. 0/1  ✓ |
| `c_mon2` | constant | `0x70BDD` | `0x0BDD` | scalar | u8 be | `X` |  | Configuration switch - System monitoring level 2 0/1  ✓ |
| `c_write_ad_ena` | constant | `0x70DEF` | `0x0DEF` | scalar | u8 le | `1.0*X` |  | Configuration switch - Adaptation write access. 0/1  ✓ |
| `lc_dhp_ltc` | constant | `0x70E00` | `0x0E00` | scalar | u8 le | `1.0*X` |  | Configuration switch - Disable throttle dashpot when the clutch is pressed and the engine is in a pu or puc state. 0/1  ✓ |
| `lc_diag_actchk_vls_down_ready` | constant | `0x70E01` | `0x0E01` | scalar | u8 le | `1.0*X` |  | Configuration switch - Post cat lambda sensor readiness diagnostics 0/1  ✓ |
| `lc_ena_ftl_plaus` | constant | `0x70E02` | `0x0E02` | scalar | u8 le | `1.0*X` |  | Configuration switch - Fuel tank level plausibility diagnostics 0/1  ✓ |
| `lc_inh_diag_tam_plaus` | constant | `0x70E03` | `0x0E03` | scalar | u8 le | `1.0*X` |  | Configuration switch - Disable ambient temperature plausibility diagnostics 0/1  ✓ |
| `lc_lam_dly_down` | constant | `0x70E04` | `0x0E04` | scalar | u8 le | `1.0*X` |  | Configuration switch - Post cat lambda sensor signal delay diagnostics 0/1  ✓ |
| `lc_pvs_bls_bts_plaus_ena` | constant | `0x70E05` | `0x0E05` | scalar | u8 le | `1.0*X` |  | Configuration switch - Accelerator pedal vs. brake pedal input plausibillity check. 0/1  ✓ |
| `lc_scc_asr` | constant | `0x70E06` | `0x0E06` | scalar | u8 le | `1.0*X` |  | Configuration switch - Single cylinder cutoff during ASR/ESP intervention. 0/1  ✓ |
| `lc_sync_lock_cam_activ` | constant | `0x70E08` | `0x0E08` | scalar | u8 le | `1.0*X` |  | Configuration switch - Camshaft aided engine back rotation detection 0/1  ✓ |
