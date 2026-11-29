# Vanos

91 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `t_cam_sp_as_ex` | constant | `0x70092` | `0x0092` | scalar | s8 le | `-0.375*X` |  | Exhaust camshaft target offset by application system  ✓ |
| `t_cam_sp_as_in` | constant | `0x70093` | `0x0093` | scalar | s8 le | `0.375*X` |  | Intake camshaft target offset by application system  ✓ |
| `c_cam_sp_in_isapwm_min_lgrd` | constant | `0x700CE` | `0x00CE` | scalar | u16 le | `0.0014648439*X+0.00000015610694` |  |   ✓ |
| `c_t_ast_ivvt` | constant | `0x70846` | `0x0846` | scalar | u16 le | `0.1*X` |  |   ✓ |
| `c_cam_adj_rng_max_ex` | constant | `0x70AFF` | `0x0AFF` | scalar | u8 le | `0.375*X` |  |   ✓ |
| `c_cam_adj_rng_max_in` | constant | `0x70B00` | `0x0B00` | scalar | u8 le | `0.375*X` |  |   ✓ |
| `c_cam_dif_ad_max_knk` | constant | `0x70B01` | `0x0B01` | scalar | u8 le | `0.375*X` |  |   ✓ |
| `c_cam_dif_min_dly` | constant | `0x70B02` | `0x0B02` | scalar | u8 le | `0.375*X` |  |   ✓ |
| `c_cam_grd_ad_max` | constant | `0x70B03` | `0x0B03` | scalar | u8 le | `0.375*X` |  |   ✓ |
| `c_cam_grd_max_st` | constant | `0x70B04` | `0x0B04` | scalar | u8 le | `0.375*X` |  |   ✓ |
| `c_cam_hys_ad_ivvt` | constant | `0x70B05` | `0x0B05` | scalar | u8 le | `0.375*X` |  |   ✓ |
| `c_cam_hys_add_ivvt_adh` | constant | `0x70B06` | `0x0B06` | scalar | u8 le | `0.375*X` |  |   ✓ |
| `c_cam_hys_ref` | constant | `0x70B07` | `0x0B07` | scalar | u8 le | `0.375*X` |  |   ✓ |
| `c_cam_ini_ex` | constant | `0x70B08` | `0x0B08` | scalar | u8 le | `-0.375*X-60.0` |  | Initialization value for the exhaust camshaft  ✓ |
| `c_cam_ini_in` | constant | `0x70B09` | `0x0B09` | scalar | u8 le | `0.375*X+60.0` |  | Initialization value for the intake camshaft  ✓ |
| `c_cam_op_ex` | constant | `0x70B0A` | `0x0B0A` | scalar | u8 le | `0.375*X+175.0` |  | Exhaust cam duration. Used for overlap calculations  ✓ |
| `c_cam_op_in` | constant | `0x70B0B` | `0x0B0B` | scalar | u8 le | `0.375*X+175.0` |  | Intake cam duration. Used for overlap calculations  ✓ |
| `c_cam_sp_dif_max` | constant | `0x70B0C` | `0x0B0C` | scalar | u8 le | `0.375*X` |  |   ✓ |
| `c_crlc_cam_ad_ivvt` | constant | `0x70B2E` | `0x0B2E` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_crlc_cam_ad_st_ivvt` | constant | `0x70B2F` | `0x0B2F` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_crlc_ref_ivvt` | constant | `0x70B37` | `0x0B37` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_fac_cam_dif_ctl_1` | constant | `0x70B50` | `0x0B50` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_fac_cam_dif_ctl_2` | constant | `0x70B51` | `0x0B51` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_fac_cam_sp_in_isapwm_min` | constant | `0x70B52` | `0x0B52` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_fac_cam_sp_pl_cat_var` | constant | `0x70B53` | `0x0B53` | scalar | u8 le | `0.00390625*X` |  | Vanos setpoint weakening factor during part load for cat-preparation variant  ✓ |
| `c_fac_dly_ivvt_hld` | constant | `0x70B66` | `0x0B66` | scalar | u8 le | `0.0625*X` |  |   ✓ |
| `c_fac_ivvt_ch_2_red` | constant | `0x70B6F` | `0x0B6F` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_fac_t_ivvt_adh_1` | constant | `0x70B73` | `0x0B73` | scalar | u8 le | `0.0625*X` |  |   ✓ |
| `c_fac_t_ivvt_adh_2` | constant | `0x70B74` | `0x0B74` | scalar | u8 le | `0.0625*X` |  |   ✓ |
| `c_hys_ini_ivvt` | constant | `0x70B95` | `0x0B95` | scalar | u8 le | `0.375*X` |  |   ✓ |
| `c_ivvtpwm_adc_ex` | constant | `0x70BB0` | `0x0BB0` | scalar | u8 le | `0.390625*X` |  |   ✓ |
| `c_ivvtpwm_adc_in` | constant | `0x70BB1` | `0x0BB1` | scalar | u8 le | `0.390625*X` |  |   ✓ |
| `c_ivvtpwm_rtd_ex` | constant | `0x70BB2` | `0x0BB2` | scalar | u8 le | `0.390625*X` |  |   ✓ |
| `c_ivvtpwm_rtd_in` | constant | `0x70BB3` | `0x0BB3` | scalar | u8 le | `0.390625*X` |  |   ✓ |
| `c_n_cam_ad_max` | constant | `0x70BE2` | `0x0BE2` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_nr_cam_1_cam_2_ebr_det` | constant | `0x70C2C` | `0x0C2C` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_nr_cam_1_edge_ebr_det` | constant | `0x70C2D` | `0x0C2D` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_sum_cyc_cam_ex_diag` | constant | `0x70C5B` | `0x0C5B` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_sum_seg_dly_ivvthpwm` | constant | `0x70C6E` | `0x0C6E` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_t_cam_sp_lgrd` | constant | `0x70C75` | `0x0C75` | scalar | u8 le | `10.0*X` |  |   ✓ |
| `c_t_cam_sp_lgrd_cat` | constant | `0x70C76` | `0x0C76` | scalar | u8 le | `10.0*X` |  |   ✓ |
| `c_t_cam_sp_lgrd_ch_2` | constant | `0x70C77` | `0x0C77` | scalar | u8 le | `10.0*X` |  |   ✓ |
| `c_t_is_ivvt_ch_2_red` | constant | `0x70C9A` | `0x0C9A` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_toil_min_ivvt_at` | constant | `0x70D5B` | `0x0D5B` | scalar | u8 le | `0.79607843*X-48.0` |  |   ✓ |
| `c_toil_min_ivvt_mt` | constant | `0x70D5C` | `0x0D5C` | scalar | u8 le | `0.79607843*X-48.0` |  |   ✓ |
| `c_vb_ivvt_diag` | constant | `0x70D86` | `0x0D86` | scalar | u8 le | `0.10196078*X` |  |   ✓ |
| `c_vb_max_ivvt` | constant | `0x70D87` | `0x0D87` | scalar | u8 le | `0.10196078*X` |  |   ✓ |
| `c_vb_min_ivvt` | constant | `0x70D8A` | `0x0D8A` | scalar | u8 le | `0.10196078*X` |  |   ✓ |
| `c_cor_cam_ex_ref` | constant | `0x70E24` | `0x0E24` | scalar | s8 le | `0.375*X` |  |   ✓ |
| `c_cor_cam_in_ref` | constant | `0x70E25` | `0x0E25` | scalar | s8 le | `0.375*X` |  |   ✓ |
| `c_ivvthpwm_ad_ofs_ex` | constant | `0x70E2C` | `0x0E2C` | scalar | s8 le | `0.39062745*X+0.00031372549` |  |   ✓ |
| `id_dly_st_ivvt__toil` | table | `0x758EE` | `0x58EE` | 6 | u8 le | `100.0*X` | Y: `ldpm_toil_3` |   ✓ |
| `id_ivvthpwm_cor_ad__vel_drift` | table | `0x75996` | `0x5996` | 6 | u8 le | `0.390625*X` | Y: `ldp_vel_drift__ivvthpwm_cor_ad` |   ✓ |
| `id_sum_cam_ad__toil` | table | `0x75E27` | `0x5E27` | 6 | u8 le | `1.0*X` | Y: `ldpm_toil_3` |   ✓ |
| `ip_cam_sp_add_cat_pl_ex__tco_st_` | table | `0x75FD6` | `0x5FD6` | 8 × 4 | u8 le | `-0.375*X+48.0` | X: `ldpm_km_ctr_1`, Y: `ldpm_tco_st_6` |   ✓ |
| `ip_cam_sp_add_ex_ch_2_is_at__tco` | table | `0x75FF6` | `0x5FF6` | 8 × 4 | u8 le | `0.375*X-48.0` | X: `ldpm_km_ctr_1`, Y: `ldpm_tco_st_6` |   ✓ |
| `ip_cam_sp_add_ex_ch_2_is_mt__tco` | table | `0x76016` | `0x6016` | 8 × 4 | u8 le | `0.375*X-48.0` | X: `ldpm_km_ctr_1`, Y: `ldpm_tco_st_6` |   ✓ |
| `ip_cam_sp_add_in_ch_2_is_at__tco` | table | `0x76036` | `0x6036` | 8 × 4 | u8 le | `0.375*X-48.0` | X: `ldpm_km_ctr_1`, Y: `ldpm_tco_st_6` |   ✓ |
| `ip_cam_sp_add_in_ch_2_is_mt__tco` | table | `0x76056` | `0x6056` | 8 × 4 | u8 le | `0.375*X-48.0` | X: `ldpm_km_ctr_1`, Y: `ldpm_tco_st_6` |   ✓ |
| `ip_cam_sp_in_isapwm_min__isapwm_` | table | `0x76076` | `0x6076` | 5 × 2 | u8 le | `0.375*X-48.0` | X: `ldpm_maf_16`, Y: `ldpm_isapwm_2` |   ✓ |
| `ip_cam_sp_tco_1_ex_fl__n` | table | `0x76080` | `0x6080` | 16 | u8 le | `-0.375*X-60.0` | Y: `ldpm_n_5` | Exhaust camshaft setpoint during full load. Cold engine  ✓ |
| `ip_cam_sp_tco_1_ex_is__n__maf_iv` | table | `0x76090` | `0x6090` | 6 × 6 | u8 le | `-0.375*X-60.0` | X: `ldpm_maf_ivvt_1`, Y: `ldpm_n_13` | Exhaust camshaft setpoint during idle. Cold engine  ✓ |
| `ip_cam_sp_tco_1_ex_pl__n__maf_iv` | table | `0x760B4` | `0x60B4` | 16 × 12 | u8 le | `-0.375*X-60.0` | X: `ldpm_maf_ivvt_2`, Y: `ldpm_n_5` | Exhaust camshaft setpoint during part load. Cold engine  ✓ |
| `ip_cam_sp_tco_1_in_fl__n` | table | `0x76174` | `0x6174` | 16 | u8 le | `0.375*X+60.0` | Y: `ldpm_n_5` | Intake camshaft setpoint during full load. Cold engine  ✓ |
| `ip_cam_sp_tco_1_in_is__n__maf_iv` | table | `0x76184` | `0x6184` | 6 × 6 | u8 le | `0.375*X+60.0` | X: `ldpm_maf_ivvt_1`, Y: `ldpm_n_13` | Intake camshaft setpoint during idle. Cold engine  ✓ |
| `ip_cam_sp_tco_1_in_pl__n__maf_iv` | table | `0x761A8` | `0x61A8` | 16 × 12 | u8 le | `0.375*X+60.0` | X: `ldpm_maf_ivvt_2`, Y: `ldpm_n_5` | Intake camshaft setpoint during part load. Cold engine  ✓ |
| `ip_cam_sp_tco_2_ex_fl__n` | table | `0x76268` | `0x6268` | 16 | u8 le | `-0.375*X-60.0` | Y: `ldpm_n_5` | Exhaust camshaft setpoint during full load. Warm engine  ✓ |
| `ip_cam_sp_tco_2_ex_is__n__maf_iv` | table | `0x76278` | `0x6278` | 6 × 6 | u8 le | `-0.375*X-60.0` | X: `ldpm_maf_ivvt_1`, Y: `ldpm_n_13` | Exhaust camshaft setpoint during idle. Warm engine  ✓ |
| `ip_cam_sp_tco_2_ex_pl__n__maf_iv` | table | `0x7629C` | `0x629C` | 16 × 12 | u8 le | `-0.375*X-60.0` | X: `ldpm_maf_ivvt_2`, Y: `ldpm_n_5` | Exhaust camshaft setpoint during part load. Warm engine  ✓ |
| `ip_cam_sp_tco_2_in_fl__n` | table | `0x7635C` | `0x635C` | 16 | u8 le | `0.375*X+60.0` | Y: `ldpm_n_5` | Intake camshaft setpoint during full load. Warm engine  ✓ |
| `ip_cam_sp_tco_2_in_is__n__maf_iv` | table | `0x7636C` | `0x636C` | 6 × 6 | u8 le | `0.375*X+60.0` | X: `ldpm_maf_ivvt_1`, Y: `ldpm_n_13` | Intake camshaft setpoint during idle. Warm engine  ✓ |
| `ip_cam_sp_tco_2_in_pl__n__maf_iv` | table | `0x76390` | `0x6390` | 16 × 12 | u8 le | `0.375*X+60.0` | X: `ldpm_maf_ivvt_2`, Y: `ldpm_n_5` | Intake camshaft setpoint during part load. Warm engine  ✓ |
| `ip_fac_cam_sp_ex_is__tco__tco_st` | table | `0x76673` | `0x6673` | 8 × 8 | u8 le | `0.03125*X-4.0` | X: `ldpm_tco_st_4`, Y: `ldpm_tco_17` | Engine coolant temperature blending factor for transition from cam_sp_tco1 to cam_sp_tco2 during idle. Exhaust camshaft  ✓ |
| `ip_fac_cam_sp_ex_pl__tco__tco_st` | table | `0x766B3` | `0x66B3` | 8 × 8 | u8 le | `0.03125*X-4.0` | X: `ldpm_tco_st_4`, Y: `ldpm_tco_17` | Engine coolant temperature blending factor for transition from cam_sp_tco1 to cam_sp_tco2 during part and full load. Exhaust camshaft  ✓ |
| `ip_fac_cam_sp_in_is__tco__tco_st` | table | `0x766F3` | `0x66F3` | 8 × 8 | u8 le | `0.03125*X-4.0` | X: `ldpm_tco_st_4`, Y: `ldpm_tco_17` | Engine coolant temperature blending factor for transition from cam_sp_tco1 to cam_sp_tco2 during idle. Intake camshaft  ✓ |
| `ip_fac_cam_sp_in_pl__tco__tco_st` | table | `0x76733` | `0x6733` | 8 × 8 | u8 le | `0.03125*X-4.0` | X: `ldpm_tco_st_4`, Y: `ldpm_tco_17` | Engine coolant temperature blending factor for transition from cam_sp_tco1 to cam_sp_tco2 during part and full load. Intake camshaft  ✓ |
| `ip_fac_ivvt_ch__n__maf_ivvt` | table | `0x768B4` | `0x68B4` | 6 × 6 | u8 le | `0.00390625*X` | X: `ldp_maf_ivvt__cam_fac_ch`, Y: `ldp_n_32__cam_fac_ch` | Weighting factor for ip_cam_sp_add_cat_pl_ex__tco_st  ✓ |
| `ip_fac_ivvtpwm_vb__vb` | table | `0x768D8` | `0x68D8` | 3 | u8 le | `0.0078125*X` | Y: `ldp_vb__fac_ivvtpwm_vb` |   ✓ |
| `ip_ivvthpwm__tmag__vb` | table | `0x77858` | `0x7858` | 6 × 4 | u8 le | `0.390625*X` | X: `ldp_vb__ivvthpwm`, Y: `ldpm_tmag_1` |   ✓ |
| `ip_t_dly_add_ivvt_adc_ex__toil` | table | `0x78265` | `0x8265` | 8 | u8 le | `0.625*X` | Y: `ldpm_toil_2` |   ✓ |
| `ip_t_dly_add_ivvt_adc_in__toil` | table | `0x7826D` | `0x826D` | 8 | u8 le | `0.625*X` | Y: `ldpm_toil_2` |   ✓ |
| `ip_t_dly_add_ivvt_rtd_ex__toil` | table | `0x78285` | `0x8285` | 8 | u8 le | `0.625*X` | Y: `ldpm_toil_2` |   ✓ |
| `ip_t_dly_add_ivvt_rtd_in__toil` | table | `0x7828D` | `0x828D` | 8 | u8 le | `0.625*X` | Y: `ldpm_toil_2` |   ✓ |
| `ip_t_sum_min_ivvt_adc_ex__n__toi` | table | `0x78349` | `0x8349` | 3 × 3 | u8 le | `0.625*X` | X: `ldpm_toil_4`, Y: `ldpm_n_32_50` |   ✓ |
| `ip_t_sum_min_ivvt_adc_in__n__toi` | table | `0x78352` | `0x8352` | 3 × 3 | u8 le | `0.625*X` | X: `ldpm_toil_4`, Y: `ldpm_n_32_50` |   ✓ |
| `ip_t_sum_min_ivvt_rtd_ex__n__toi` | table | `0x7835F` | `0x835F` | 3 × 3 | u8 le | `0.625*X` | X: `ldpm_toil_4`, Y: `ldpm_n_32_50` |   ✓ |
| `ip_t_sum_min_ivvt_rtd_in__n__toi` | table | `0x78368` | `0x8368` | 3 × 3 | u8 le | `0.625*X` | X: `ldpm_toil_4`, Y: `ldpm_n_32_50` |   ✓ |
| `ip_tmag__toil__tco` | table | `0x78FC6` | `0x8FC6` | 10 × 10 | u8 le | `0.79607843*X-48.0` | X: `ldp_tco__tmag`, Y: `ldp_toil__tmag` | Vanos solenoid temperature  ✓ |
| `ip_toil_max_ivvt__n` | table | `0x7903A` | `0x903A` | 6 | u8 le | `0.79607843*X-48.0` | Y: `ldpm_n_32_22` |   ✓ |
| `ip_toil_max_ivvt_diag__n` | table | `0x79040` | `0x9040` | 4 | u8 le | `0.79607843*X-48.0` | Y: `ldpm_n_32_47` | Maximum oil temperature for adhesion detection and mechanical IVVT-diagnosis  ✓ |
| `ip_toil_min_ivvt_diag__n` | table | `0x79044` | `0x9044` | 4 | u8 le | `0.79607843*X-48.0` | Y: `ldpm_n_32_47` | Minimum oil temperature for adhesion detection and mechanical IVVT-diagnosis  ✓ |
