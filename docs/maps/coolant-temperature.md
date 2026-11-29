# Coolant Temperature

61 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_inc_ctr_dly_tco_ex_plaus` | constant | `0x706C6` | `0x06C6` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_n_tco_ex_plaus_min` | constant | `0x707BE` | `0x07BE` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_t_es_tco_plaus_max` | constant | `0x708BC` | `0x08BC` | scalar | u16 le | `1.0*X` |  | Maximum engine stop time for coolant temperature plausibility diagnosis  ✓ |
| `c_t_puc_tco_ex_plaus_diag` | constant | `0x708F4` | `0x08F4` | scalar | u16 le | `0.1*X0` |  | Maximum duration of trailing throttle fuel cut phase for radiator outlet temperature sensor diagnosis  ✓ |
| `c_t_tia_tco_diag` | constant | `0x70912` | `0x0912` | scalar | u16 le | `0.1*X00` |  | Duration for coolant temperature sensor diagnosis  ✓ |
| `c_tia_tco_ex_diag` | constant | `0x70970` | `0x0970` | scalar | u16 le | `0.1*X000` |  | Minimum intake air temperature for radiator outlet temperature sensor diagnosis  ✓ |
| `c_ectpwm_min_tco_ex_plaus` | constant | `0x70B4C` | `0x0B4C` | scalar | u8 le | `0.390625*X` |  |   ✓ |
| `c_t_tco_sub_is_1` | constant | `0x70CC5` | `0x0CC5` | scalar | u8 le | `10.0*X` |  | Maximum time in idle before interrupt of coolant temperature model  ✓ |
| `c_t_tco_sub_is_2` | constant | `0x70CC6` | `0x0CC6` | scalar | u8 le | `10.0*X` |  | Maximum time in idle before interrupt of coolant temperature model  ✓ |
| `c_tco_cat_var` | constant | `0x70CDA` | `0x0CDA` | scalar | u8 le | `0.75*X-48.0` |  | Minimum engine coolant temperature for manual adjustment of fuel mixture - cat-preparation (SA199)  ✓ |
| `c_tco_dif_diag_max` | constant | `0x70CDC` | `0x0CDC` | scalar | u8 le | `0.75*X` |  |   ✓ |
| `c_tco_dif_max_rest` | constant | `0x70CDD` | `0x0CDD` | scalar | u8 le | `0.75*X` |  | Coolant temperature threshold to detect a restart  ✓ |
| `c_tco_es_dew` | constant | `0x70CE0` | `0x0CE0` | scalar | u8 le | `0.75*X` |  |   ✓ |
| `c_tco_ex_dif_plaus_min` | constant | `0x70CE2` | `0x0CE2` | scalar | u8 le | `0.75*X` |  |   ✓ |
| `c_tco_ex_tco_ex_plaus_diag` | constant | `0x70CE7` | `0x0CE7` | scalar | u8 le | `0.75*X` |  | Minimum radiator outlet temperature difference between engine start and diagnosis  ✓ |
| `c_tco_grd_max` | constant | `0x70CEA` | `0x0CEA` | scalar | u8 le | `0.75*X` |  | Maximum change gradient for the coolant temperature  ✓ |
| `c_tco_grd_max_diag` | constant | `0x70CEB` | `0x0CEB` | scalar | u8 le | `0.75*X` |  | Maximum coolant temperature change gradient for diagnostis  ✓ |
| `c_tco_max_diag` | constant | `0x70CF0` | `0x0CF0` | scalar | u8 le | `0.75*X-48.0` |  | maximum allowed coolant temperature  ✓ |
| `c_tco_min_diag` | constant | `0x70CFB` | `0x0CFB` | scalar | u8 le | `0.75*X-48.0` |  | minimum allowed coolant temperature  ✓ |
| `c_tco_st` | constant | `0x70D15` | `0x0D15` | scalar | u8 le | `0.75*X-48.0` |  | Temperature threshold for coolant temperature at engine start  ✓ |
| `c_tco_st_ect_plaus_diag` | constant | `0x70D17` | `0x0D17` | scalar | u8 le | `0.75*X-48.0` |  | Coolant temperature constant used to detect a cold engine  ✓ |
| `c_tco_st_tco_ex_plaus_lim` | constant | `0x70D1A` | `0x0D1A` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tco_st_tco_ex_plaus_max` | constant | `0x70D1B` | `0x0D1B` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tco_st_tco_ex_plaus_min` | constant | `0x70D1C` | `0x0D1C` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tco_st_tco_ex_st_dif_min` | constant | `0x70D1D` | `0x0D1D` | scalar | u8 le | `0.75*X-96.0` |  |   ✓ |
| `c_tco_stop_plaus_max` | constant | `0x70D1E` | `0x0D1E` | scalar | u8 le | `0.75*X-48.0` |  | Maximum plausible coolant temperature after engine stop  ✓ |
| `c_tco_sub_bol_1` | constant | `0x70D1F` | `0x0D1F` | scalar | u8 le | `0.75*X-48.0` |  | Bottom limit of coolant temperature subsitute value when intake air temperature is lower than c_tia_diag  ✓ |
| `c_tco_sub_bol_2` | constant | `0x70D20` | `0x0D20` | scalar | u8 le | `0.75*X-48.0` |  | Bottom limit of coolant temperature subsitute value when intake air temperature is higher than c_tia_diag or if there is an intake air temperature sensor error  ✓ |
| `c_tco_sub_tol` | constant | `0x70D21` | `0x0D21` | scalar | u8 le | `0.75*X-48.0` |  | Top limit of coolant temperature subsitute value  ✓ |
| `c_tco_tco_ex_plaus_diag` | constant | `0x70D23` | `0x0D23` | scalar | u8 le | `0.75*X` |  | Coolant temperature and radiator outlet temperature plausiblization difference  ✓ |
| `c_tco_tco_ex_plaus_diag_min` | constant | `0x70D24` | `0x0D24` | scalar | u8 le | `0.75*X-48.0` |  | Minimum coolant temperature for a "no error" diagnosis result  ✓ |
| `c_tco_tco_ex_plaus_min` | constant | `0x70D25` | `0x0D25` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tco_tmot_sta` | constant | `0x70D28` | `0x0D28` | scalar | u8 le | `0.75*X-48.0` |  | Temperature threshold for activating the overtemperature warning light  ✓ |
| `c_tia_diag` | constant | `0x70D3F` | `0x0D3F` | scalar | u8 le | `0.75*X-48.0` |  | Intake air temperature threshold for coolant temperature sensor diagnosis  ✓ |
| `c_tia_st_tco_ex_plaus_max` | constant | `0x70D4C` | `0x0D4C` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tia_st_tco_ex_plaus_min` | constant | `0x70D4D` | `0x0D4D` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tia_tco_diag` | constant | `0x70D50` | `0x0D50` | scalar | u8 le | `0.75*X-48.0` |  | Minimum intake air temperature for coolant temperature sensor diagnosis  ✓ |
| `c_tmot_sum_hys` | constant | `0x70D52` | `0x0D52` | scalar | u8 le | `0.75*X` |  | Hysteresis for temperature threshold  c_tco_tmot_sta  ✓ |
| `c_vs_tco_ex_plaus_min` | constant | `0x70DEE` | `0x0DEE` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_tam_min_tco_ex_plaus_diag` | constant | `0x70E39` | `0x0E39` | scalar | s8 le | `1.0*X` |  | Ambient temperature threshold for radiator outlet temperature sensor diagnosis  ✓ |
| `c_tco_ex_dif_diag` | constant | `0x70E3D` | `0x0E3D` | scalar | s8 le | `0.75*X` |  | Difference between TCO and TCO - TCO_EX diagnosis  ✓ |
| `c_t_dly_diag_tco_ex_plaus` | constant | `0x70EA6` | `0x0EA6` | scalar | u32 le | `0.1*X` |  |   ✓ |
| `c_t_tco_grd_max_mon` | constant | `0x71302` | `0x1302` | scalar | u8 le | `0.04*X` |  | Minimum time before a new change of the coolant temperature monitor value is allowed  ✓ |
| `c_tco_grd_max_mon` | constant | `0x71304` | `0x1304` | scalar | u8 le | `0.75*X` |  | Maximum allowed gradient for the coolant temperature monitoring value  ✓ |
| `c_tco_sub_thd_max_mon` | constant | `0x71305` | `0x1305` | scalar | u8 le | `0.75*X-48.0` |  | Maximum coolant substitute temperature while coolant temperature is lower than c_tco_thd_min_mon  ✓ |
| `c_tco_thd_min_mon` | constant | `0x71306` | `0x1306` | scalar | u8 le | `0.75*X-48.0` |  | Minimum coolant temperature while coolant  substitute temperature is higher than c_tco_sub_thd_max_mon  ✓ |
| `id_t_tco_min__tco_st` | table | `0x75E6F` | `0x5E6F` | 6 | u8 le | `10.0*X` | Y: `ldpm_tco_st_8` | Locking time after start for lambda activation monitoring  ✓ |
| `id_tco_mon2__idx` | table | `0x75E85` | `0x5E85` | 10 | u8 le | `0.75*X-48.0` | Y: `ldpm_tst_rec_idx_mon2` |   ✓ |
| `ip_fac_is_ivvt__tco__tco_st` | table | `0x76866` | `0x6866` | 8 × 8 | u8 le | `0.03125*X-4.0` | X: `ldpm_tco_st_4`, Y: `ldpm_tco_17` | Engine coolant temperature blending factor for transition from tco_1_is to tco_2_is during idle. Used to blend injection and ignition tables  ✓ |
| `ip_fac_pl_ivvt__tco__tco_st` | table | `0x76A98` | `0x6A98` | 8 × 8 | u8 le | `0.03125*X-4.0` | X: `ldpm_tco_st_4`, Y: `ldpm_tco_17` | Engine coolant temperature blending factor for transition from tco_1 to tco_2 during part and full load. Used to blend injection and ignition tables  ✓ |
| `ip_fac_t_dly__tco__tco_st` | table | `0x76BC5` | `0x6BC5` | 8 × 8 | u8 le | `0.03125*X-4.0` | X: `ldpm_tco_st_4`, Y: `ldpm_tco_17` |   ✓ |
| `ip_tco_sub_inc__maf_kgh` | table | `0x7848D` | `0x848D` | 4 | u8 le | `0.75*X` | Y: `ldp_maf_kgh__tco_sub_inc` | Coolant temperature substitute increment value  ✓ |
| `ip_ctr_dly_tco_ex_plaus__tco_st__tia` | table | `0x79E18` | `0x9E18` | 6 × 6 | u16 le | `1.0*X` | X: `ldp_tco_st__ctr_dly_tco_ex_plaus`, Y: `ldp_tia_st__ctr_dly_tco_ex_plaus` |   ✓ |
| `ip_t_dly_tco_1_1__n__maf` | table | `0x7BDD4` | `0xBDD4` | 8 × 8 | u16 le | `0.000078120613*X-1.2799` | X: `ldpm_maf_4`, Y: `ldpm_n_7` |   ✓ |
| `ip_t_dly_tco_1_2__n__maf` | table | `0x7BE54` | `0xBE54` | 8 × 8 | u16 le | `0.000078120613*X-1.2799` | X: `ldpm_maf_4`, Y: `ldpm_n_7` |   ✓ |
| `ip_t_dly_tco_1_is_1__n__maf` | table | `0x7BED4` | `0xBED4` | 2 × 2 | u16 le | `0.000078120613*X-1.2799` | X: `ldpm_maf_20`, Y: `ldpm_n_20` |   ✓ |
| `ip_t_dly_tco_1_is_2__n__maf` | table | `0x7BEDC` | `0xBEDC` | 2 × 2 | u16 le | `0.000078120613*X-1.2799` | X: `ldpm_maf_20`, Y: `ldpm_n_20` |   ✓ |
| `ip_t_dly_tco_2_1__n__maf` | table | `0x7C000` | `0xC000` | 8 × 8 | u16 le | `0.000078120613*X-1.2799` | X: `ldpm_maf_4`, Y: `ldpm_n_7` |   ✓ |
| `ip_t_dly_tco_2_2__n__maf` | table | `0x7C080` | `0xC080` | 8 × 8 | u16 le | `0.000078120613*X-1.2799` | X: `ldpm_maf_4`, Y: `ldpm_n_7` |   ✓ |
| `ip_t_dly_tco_2_is_1__n__maf` | table | `0x7C100` | `0xC100` | 2 × 2 | u16 le | `0.000078120613*X-1.2799` | X: `ldpm_maf_20`, Y: `ldpm_n_20` |   ✓ |
| `ip_t_dly_tco_2_is_2__n__maf` | table | `0x7C108` | `0xC108` | 2 × 2 | u16 le | `0.000078120613*X-1.2799` | X: `ldpm_maf_20`, Y: `ldpm_n_20` |   ✓ |
