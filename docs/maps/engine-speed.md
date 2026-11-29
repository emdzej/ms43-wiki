# Engine Speed

51 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_crlc_n_dly` | constant | `0x700FC` | `0x00FC` | scalar | u16 le | `0.000015258789*X` |  |   ✓ |
| `c_n_dif_ast` | constant | `0x70794` | `0x0794` | scalar | u16 le | `1.0*X` |  | Additional engine speed hysteresis to avoid a trailing throttle condition direct after start  ✓ |
| `c_n_dif_max_is` | constant | `0x70798` | `0x0798` | scalar | u16 le | `1.0*X` |  | Engine speed hysteresis before engine operating state idle  ✓ |
| `c_n_dif_max_vs_is` | constant | `0x7079A` | `0x079A` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_n_dif_min_ris` | constant | `0x7079C` | `0x079C` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_n_dyw` | constant | `0x7079E` | `0x079E` | scalar | u16 le | `1.0*X` |  | engine speed window for limited dynamics  ✓ |
| `c_n_dyw_dly` | constant | `0x707A2` | `0x07A2` | scalar | u16 le | `1.0*X` |  | Threshold limited dynamic engine speed  ✓ |
| `c_n_lim_min` | constant | `0x707A8` | `0x07A8` | scalar | u16 le | `1.0*X` |  | Engine speed threshold for overrevving event  ✓ |
| `c_n_max_lgrd_dec` | constant | `0x707AC` | `0x07AC` | scalar | u16 le | `0.125*X` |  |   ✓ |
| `c_n_max_lgrd_diag` | constant | `0x707AE` | `0x07AE` | scalar | u16 le | `0.125*X` |  |   ✓ |
| `c_n_max_vb_mmv` | constant | `0x707B0` | `0x07B0` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_n_max_vs_max_hys` | constant | `0x707B2` | `0x07B2` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_crlc_n_sp_min_vb` | constant | `0x70B34` | `0x0B34` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_n_ad_dyw_is` | constant | `0x70BE1` | `0x0BE1` | scalar | u8 le | `1.0*X` |  | Steady state threshold for engine speed to learn ISAPWM_AD_IS  ✓ |
| `c_n_dif_crlc` | constant | `0x70BE3` | `0x0BE3` | scalar | u8 le | `0.00390625*X` |  | Correlation factor for n_dif_mmv calculation  ✓ |
| `c_n_dif_fac` | constant | `0x70BE4` | `0x0BE4` | scalar | u8 le | `0.00390625*X` |  | Weighting factor for the idle speed variable controller  ✓ |
| `c_n_dif_max_diag` | constant | `0x70BE5` | `0x0BE5` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_n_dif_min_diag` | constant | `0x70BE6` | `0x0BE6` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_n_max_amt_add` | constant | `0x70BF0` | `0x0BF0` | scalar | u8 le | `32.0*X` |  | Offset for engine speed limit during gear shift phase 1 and 2  ✓ |
| `c_n_max_amt_gp` | constant | `0x70BF1` | `0x0BF1` | scalar | u8 le | `32.0*X` |  | Engine speed limit in case of SSG error  ✓ |
| `c_n_max_bol_st` | constant | `0x70BF2` | `0x0BF2` | scalar | u8 le | `32.0*X` |  | Engine speed threshold to detect engine stop from part load, full load or idle  ✓ |
| `c_n_max_dri_rvl` | constant | `0x70BF8` | `0x0BF8` | scalar | u8 le | `32.0*X` |  | Engine speed limit AT-vehicle in reverse gear  ✓ |
| `c_n_max_hys` | constant | `0x70BFD` | `0x0BFD` | scalar | u8 le | `32.0*X` |  | Engine speed hysteresis to re-enable the injection  ✓ |
| `c_n_max_hys_diag` | constant | `0x70BFE` | `0x0BFE` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_max_hys_max` | constant | `0x70BFF` | `0x0BFF` | scalar | u8 le | `32.0*X` |  | Engine speed hysteresis to enable all the injectors  ✓ |
| `c_n_max_hys_ti_cor_diag` | constant | `0x70C02` | `0x0C02` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_max_iga_cor_cam_dif` | constant | `0x70C03` | `0x0C03` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_max_max_add` | constant | `0x70C06` | `0x0C06` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_max_min_diag` | constant | `0x70C07` | `0x0C07` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_max_vs_diag` | constant | `0x70C0D` | `0x0C0D` | scalar | u8 le | `32.0*X` |  | Maximum engine speed (limitation) in case of vehicle speed error  ✓ |
| `c_n_min_vs_max` | constant | `0x70C1C` | `0x0C1C` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_vs_min_diag` | constant | `0x70C28` | `0x0C28` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_t_n_dif_ast` | constant | `0x70CB2` | `0x0CB2` | scalar | u8 le | `0.1*X` |  | Active duration for c_n_dif_ast after engine start  ✓ |
| `c_n_grd_low_n` | constant | `0x70E2E` | `0x0E2E` | scalar | s8 le | `32.0*X` |  |   ✓ |
| `c_n_dif_low_n` | constant | `0x70E72` | `0x0E72` | scalar | s16 le | `1.0*X` |  |   ✓ |
| `c_n_dif_min_mmv` | constant | `0x70E74` | `0x0E74` | scalar | s16 le | `1.0*X` |  | Minimum threshold for n_dif_mmv limitation  ✓ |
| `c_n_32_dif_max_mon` | constant | `0x712F2` | `0x12F2` | scalar | u8 le | `32.0*X` |  | Maximum difference between n_32 and the monitoring systems n_32 substitute value  ✓ |
| `id_n_32_mon2__idx` | table | `0x75CD2` | `0x5CD2` | 10 | u8 le | `32.0*X` | Y: `ldpm_tst_rec_idx_mon2` | Monitoring of engine speed  ✓ |
| `id_n_max_at__gear` | table | `0x75D2C` | `0x5D2C` | 6 | u8 le | `32.0*X` | Y: `ldpm_gear_3` | Engine speed limiter, soft limiter, automatic gearbox  ✓ |
| `id_n_max_cycnr__vs` | table | `0x75D32` | `0x5D32` | 5 | u8 le | `1.0*X` | Y: `ldp_vs__n_max_cycnr` | Number of cycles to increase by 1 the cylinder shut - off level in case of over speed fuel shut - off  ✓ |
| `id_n_max_cycnr_diag__n` | table | `0x75D37` | `0x5D37` | 4 | u8 le | `1.0*X` | Y: `ldp_n_32__n_max_cycnr_diag` |   ✓ |
| `id_n_max_max_at__gear` | table | `0x75D3B` | `0x5D3B` | 6 | u8 le | `32.0*X` | Y: `ldpm_gear_3` | Engine speed limiter, hard limiter, automatic gearbox  ✓ |
| `id_n_max_max_mt__gear` | table | `0x75D41` | `0x5D41` | 6 | u8 le | `32.0*X` | Y: `ldpm_gear_3` | Engine speed limiter, hard limiter, manual gearbox  ✓ |
| `id_n_max_mt__gear` | table | `0x75D47` | `0x5D47` | 6 | u8 le | `32.0*X` | Y: `ldpm_gear_3` | Engine speed limiter, soft limiter, manual gearbox  ✓ |
| `ip_n_max_inf__tco` | table | `0x77C92` | `0x7C92` | 3 | u8 le | `32.0*X` | Y: `ldp_tco__n_max_inf` | Engine speed threshold for intercept function  ✓ |
| `ip_n_max_tol_st__tco` | table | `0x77C97` | `0x7C97` | 4 | u8 le | `32.0*X` | Y: `ldpm_tco_8` | Engine speed limit during engine start  ✓ |
| `id_n_max_lgrd__gear` | table | `0x79246` | `0x9246` | 6 | u16 le | `0.125*X` | Y: `ldpm_gear_1` |   ✓ |
| `id_n_max_lgrd_at__gear` | table | `0x79252` | `0x9252` | 6 | u16 le | `0.125*X` | Y: `ldpm_gear_1` |   ✓ |
| `id_n_max_vs_max_at__gear` | table | `0x7925E` | `0x925E` | 6 | u16 le | `1.0*X` | Y: `ldpm_gear_3` | Engine speed limiter in case of vehicle speed limitation, automatic gearbox  ✓ |
| `id_n_max_vs_max_mt__gear` | table | `0x7926A` | `0x926A` | 6 | u16 le | `1.0*X` | Y: `ldpm_gear_3` | Engine speed limiter in case of vehicle speed limitation, manual gearbox  ✓ |
| `id_pat_fcut__nr_pat` | table | `0x7930A` | `0x930A` | 14 | u16 le | `1.0*X` | Y: `ldp_nr_pat__pat_fcut` |   ✓ |
