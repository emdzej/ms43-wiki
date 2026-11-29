# Lambda Controller

253 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `t_lshpwm_as_down_1` | constant | `0x7009C` | `0x009C` | scalar | s8 le | `0.39062745*X+0.00031372549` |  | Downstream lambda sensor heater duty cycle offset- Bank 1  ✓ |
| `t_lshpwm_as_down_2` | constant | `0x7009D` | `0x009D` | scalar | s8 le | `0.39062745*X+0.00031372549` |  | Downstream lambda sensor heater duty cycle offset - Bank 2  ✓ |
| `t_lshpwm_as_up_1` | constant | `0x7009E` | `0x009E` | scalar | s8 le | `0.39062745*X+0.00031372549` |  | Upstream lambda sensor heater duty cycle offset - Bank 1  ✓ |
| `t_lshpwm_as_up_2` | constant | `0x7009F` | `0x009F` | scalar | s8 le | `0.39062745*X+0.00031372549` |  | Upstream lambda sensor heater duty cycle offset - Bank 2  ✓ |
| `c_crlc_lam_mv_dly` | constant | `0x700F8` | `0x00F8` | scalar | u16 le | `0.000015258789*X` |  |   ✓ |
| `c_fac_vls_dly_frq_afl` | constant | `0x70694` | `0x0694` | scalar | u16 le | `0.000030517585*X` |  |   ✓ |
| `c_fac_vls_dly_frq_afr` | constant | `0x70696` | `0x0696` | scalar | u16 le | `0.000030517585*X` |  |   ✓ |
| `c_fac_vls_frq_2` | constant | `0x70698` | `0x0698` | scalar | u16 le | `0.000030517585*X` |  |   ✓ |
| `c_fac_vls_swi_2` | constant | `0x7069A` | `0x069A` | scalar | u16 le | `0.000030517585*X` |  |   ✓ |
| `c_lam_cycnr` | constant | `0x706EE` | `0x06EE` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  | Time delay before closing the A/F regulation loop  ✓ |
| `c_lam_cycnr_diag` | constant | `0x706F0` | `0x06F0` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_lam_dif_hys_cp` | constant | `0x706F2` | `0x06F2` | scalar | u16 le | `0.0015258789*X` |  |   ✓ |
| `c_lam_dif_sav_min_diag` | constant | `0x706F4` | `0x06F4` | scalar | u16 le | `0.0015258789*X` |  |   ✓ |
| `c_lam_hys_open` | constant | `0x706F6` | `0x06F6` | scalar | u16 le | `0.0015258789*X` |  |   ✓ |
| `c_lam_maf_min_diag` | constant | `0x706F8` | `0x06F8` | scalar | u16 le | `0.25*X` |  |   ✓ |
| `c_lam_max` | constant | `0x706FA` | `0x06FA` | scalar | u16 le | `0.0015258789*X-50.0` |  | Maximum TI_LAM value  ✓ |
| `c_lam_max_fsd` | constant | `0x706FC` | `0x06FC` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_lam_min` | constant | `0x706FE` | `0x06FE` | scalar | u16 le | `0.0015258789*X-50.0` |  | Minimum TI_LAM value  ✓ |
| `c_lam_min_cp` | constant | `0x70700` | `0x0700` | scalar | u16 le | `0.0015258789*X-50.0` |  | LAM threshold for activation conditions of LEARNING mode  ✓ |
| `c_lam_min_fsd` | constant | `0x70702` | `0x0702` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_lam_min_tra_ld` | constant | `0x70704` | `0x0704` | scalar | u16 le | `0.000015258787*X+0.000000041213453` |  |   ✓ |
| `c_lam_mv_crlc_cat` | constant | `0x70706` | `0x0706` | scalar | u16 le | `0.000015258789*X` |  |   ✓ |
| `c_lam_mv_dif_cor_max_cp` | constant | `0x70708` | `0x0708` | scalar | u16 le | `0.0015258789*X-50.0` |  | LAM_MV_DIF_COR_CP threshold for activation conditions of LEARNING mode  ✓ |
| `c_lam_mv_dif_cp_diagcps` | constant | `0x7070A` | `0x070A` | scalar | u16 le | `0.0015258789*X` |  |   ✓ |
| `c_lam_mv_dif_cp_dly` | constant | `0x7070C` | `0x070C` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_lam_mv_dif_cp_dly_diag` | constant | `0x7070E` | `0x070E` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_lam_mv_dif_cp_fsd` | constant | `0x70714` | `0x0714` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_lam_mv_dyw_cat` | constant | `0x70716` | `0x0716` | scalar | u16 le | `0.0015258789*X` |  |   ✓ |
| `c_lam_mv_dyw_dly` | constant | `0x70718` | `0x0718` | scalar | u16 le | `0.0015258789*X` |  |   ✓ |
| `c_lam_mv_mmv_dif_cp` | constant | `0x7071A` | `0x071A` | scalar | u16 le | `0.0015258789*X-50.0` |  | Intermediate threshold for updating injection time correction in NORMAL operation  ✓ |
| `c_lam_thd_sav_diag` | constant | `0x7071C` | `0x071C` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_lam_tra_max_dif_1` | constant | `0x7071E` | `0x071E` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_lam_tra_max_dif_2` | constant | `0x70720` | `0x0720` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_maf_int_afl_max_diag` | constant | `0x7073A` | `0x073A` | scalar | u16 le | `0.027777829*X` |  |   ✓ |
| `c_maf_int_afr_max_diag` | constant | `0x7073C` | `0x073C` | scalar | u16 le | `0.027777829*X` |  |   ✓ |
| `c_maf_int_dly_hst_max` | constant | `0x7073E` | `0x073E` | scalar | u16 le | `0.027777829*X` |  |   ✓ |
| `c_maf_int_lam_dly_i` | constant | `0x70744` | `0x0744` | scalar | u16 le | `0.027777829*X` |  |   ✓ |
| `c_maf_int_min_dly` | constant | `0x70748` | `0x0748` | scalar | u16 le | `0.027777829*X` |  | Threshold for MAF integral while restart of LAM after inactive  ✓ |
| `c_maf_int_min_dly_puc` | constant | `0x7074A` | `0x074A` | scalar | u16 le | `0.027777829*X` |  | Threshold for MAF integral while restart of LAM after PUC  ✓ |
| `c_maf_int_min_vls_eol` | constant | `0x7074C` | `0x074C` | scalar | u16 le | `0.027777829*X` |  |   ✓ |
| `c_maf_int_puc_vls_down` | constant | `0x7074E` | `0x074E` | scalar | u16 le | `0.027777829*X` |  |   ✓ |
| `c_maf_int_vls_cat_post_puc` | constant | `0x70750` | `0x0750` | scalar | u16 le | `0.027777829*X` |  |   ✓ |
| `c_maf_int_vls_cat_puc` | constant | `0x70752` | `0x0752` | scalar | u16 le | `0.027777829*X` |  |   ✓ |
| `c_maf_int_vls_down` | constant | `0x70754` | `0x0754` | scalar | u16 le | `0.027777829*X` |  |   ✓ |
| `c_maf_kgh_max_lsh_diag` | constant | `0x7075C` | `0x075C` | scalar | u16 le | `0.25*X` |  |   ✓ |
| `c_maf_kgh_max_puc_down_diag` | constant | `0x7075E` | `0x075E` | scalar | u16 le | `0.25*X` |  |   ✓ |
| `c_maf_kgh_min_puc_down_diag` | constant | `0x70762` | `0x0762` | scalar | u16 le | `0.25*X` |  |   ✓ |
| `c_maf_kgh_r_ls_mes_max` | constant | `0x70768` | `0x0768` | scalar | u16 le | `0.25*X` |  |   ✓ |
| `c_maf_lam_dly_p_max` | constant | `0x7076A` | `0x076A` | scalar | u16 le | `0.021194781*X` |  | Maximum MAF threshold for activation P-share  ✓ |
| `c_maf_lam_dly_p_min` | constant | `0x7076C` | `0x076C` | scalar | u16 le | `0.021194781*X` |  | Minimum MAF threshold for activation P-share  ✓ |
| `c_maf_lam_tol_tra` | constant | `0x7076E` | `0x076E` | scalar | u16 le | `0.25*X` |  | MAF high threshold to weight the injection time correction LAM_TRA  ✓ |
| `c_maf_lam_tra_bol` | constant | `0x70770` | `0x0770` | scalar | u16 le | `0.25*X` |  |   ✓ |
| `c_maf_min_vls_diag` | constant | `0x7077E` | `0x077E` | scalar | u16 le | `0.021194781*X` |  |   ✓ |
| `c_n_diagcps` | constant | `0x70792` | `0x0792` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_n_dif_diagcps` | constant | `0x70796` | `0x0796` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_n_r_ls_mes_max` | constant | `0x707B8` | `0x07B8` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_r_ls_down_dly_max` | constant | `0x70816` | `0x0816` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_r_ls_gnd_down_max_diag` | constant | `0x70818` | `0x0818` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_r_ls_gnd_up_max_diag` | constant | `0x7081A` | `0x081A` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_r_ls_min_diag` | constant | `0x7081C` | `0x081C` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_r_ls_open_down_min_diag` | constant | `0x7081E` | `0x081E` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_sum_afl_vls_min` | constant | `0x70830` | `0x0830` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_sum_cyc_min_diag` | constant | `0x70832` | `0x0832` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_sum_cycnr_min_diag` | constant | `0x70834` | `0x0834` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_t_ast_vls_down_diag` | constant | `0x7084E` | `0x084E` | scalar | u16 le | `0.1*X` |  |   ✓ |
| `c_t_cur_dly_r_down_ls_mes_max` | constant | `0x70858` | `0x0858` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  |   ✓ |
| `c_t_cur_dly_r_down_ls_mes_max_ma` | constant | `0x7085A` | `0x085A` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  |   ✓ |
| `c_t_cur_dly_r_up_ls_mes_max` | constant | `0x7085C` | `0x085C` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  |   ✓ |
| `c_t_cur_dly_r_up_ls_mes_max_max` | constant | `0x7085E` | `0x085E` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  |   ✓ |
| `c_t_cur_off_down_ls` | constant | `0x70866` | `0x0866` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  |   ✓ |
| `c_t_cur_off_up_ls` | constant | `0x70868` | `0x0868` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  |   ✓ |
| `c_t_diagcps_n_1` | constant | `0x70870` | `0x0870` | scalar | u16 le | `0.02*X` |  |   ✓ |
| `c_t_dly_ls_diag_min` | constant | `0x70888` | `0x0888` | scalar | u16 le | `0.1*X` |  |   ✓ |
| `c_t_dly_lsh_diag` | constant | `0x7088A` | `0x088A` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_t_dly_lsh_down_diag` | constant | `0x7088C` | `0x088C` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_t_es_dew_max` | constant | `0x708AA` | `0x08AA` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_t_es_dew_min` | constant | `0x708AC` | `0x08AC` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_t_es_dif_dew` | constant | `0x708AE` | `0x08AE` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_t_es_heat` | constant | `0x708B4` | `0x08B4` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_t_vls_gnd_down_diag` | constant | `0x70920` | `0x0920` | scalar | u16 le | `0.01*X` |  |   ✓ |
| `c_t_vls_gnd_up_diag` | constant | `0x70922` | `0x0922` | scalar | u16 le | `0.01*X` |  |   ✓ |
| `c_t_vls_open_up_diag` | constant | `0x70924` | `0x0924` | scalar | u16 le | `0.01*X` |  |   ✓ |
| `c_vls_cyc_afl_ratio_mv_max` | constant | `0x70A02` | `0x0A02` | scalar | u16 le | `0.0039062501*X` |  |   ✓ |
| `c_vls_cyc_afr_ratio_mv_max` | constant | `0x70A04` | `0x0A04` | scalar | u16 le | `0.0039062501*X` |  |   ✓ |
| `c_vls_cyc_ratio_mv_max` | constant | `0x70A06` | `0x0A06` | scalar | u16 le | `0.0039062501*X` |  |   ✓ |
| `c_vls_cycnr_afl_ratio_mv_max` | constant | `0x70A08` | `0x0A08` | scalar | u16 le | `0.0039062501*X` |  |   ✓ |
| `c_vls_cycnr_afr_ratio_mv_max` | constant | `0x70A0A` | `0x0A0A` | scalar | u16 le | `0.0039062501*X` |  |   ✓ |
| `c_crlc_pow_lsh_down` | constant | `0x70B35` | `0x0B35` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_crlc_pow_lsh_up` | constant | `0x70B36` | `0x0B36` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_fac_crlc_dec_down_1` | constant | `0x70B5A` | `0x0B5A` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_fac_crlc_dec_down_2` | constant | `0x70B5B` | `0x0B5B` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_fac_crlc_inc_down_1` | constant | `0x70B5E` | `0x0B5E` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_fac_crlc_inc_down_2` | constant | `0x70B5F` | `0x0B5F` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_fac_crlc_wall_dec_down_1` | constant | `0x70B60` | `0x0B60` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_fac_crlc_wall_dec_down_2` | constant | `0x70B61` | `0x0B61` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_fac_crlc_wall_inc_down_1` | constant | `0x70B64` | `0x0B64` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_fac_crlc_wall_inc_down_2` | constant | `0x70B65` | `0x0B65` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_fac_pow_lsh` | constant | `0x70B70` | `0x0B70` | scalar | u8 le | `0.0099999998*X` |  |   ✓ |
| `c_fac_vls_cat_diag_max` | constant | `0x70B8E` | `0x0B8E` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_fac_vls_cat_diag_min` | constant | `0x70B8F` | `0x0B8F` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_lam_ctl_conf` | constant | `0x70BB4` | `0x0BB4` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_lam_cycnr_max` | constant | `0x70BB5` | `0x0BB5` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_lam_fac_i_1` | constant | `0x70BB6` | `0x0BB6` | scalar | u8 le | `0.00390625*X` |  | Scale factor for TI_LAM integral component for bank nÃ¯Â¿Â½ 1  ✓ |
| `c_lam_fac_i_2` | constant | `0x70BB7` | `0x0BB7` | scalar | u8 le | `0.00390625*X` |  | Scale factor for TI_LAM integral component for bank nÃ¯Â¿Â½ 2  ✓ |
| `c_lam_fac_p` | constant | `0x70BB8` | `0x0BB8` | scalar | u8 le | `0.00390625*X` |  | Scale factor for TI_LAM proportional component  ✓ |
| `c_lam_mv_crlc` | constant | `0x70BB9` | `0x0BB9` | scalar | u8 le | `0.00390625*X` |  | Correlation factor for LAM_MV_MMV calculation  ✓ |
| `c_lam_mv_dyw` | constant | `0x70BBA` | `0x0BBA` | scalar | u8 le | `0.390625*X` |  | LAM_MV window for limited dynamics  ✓ |
| `c_lam_n_min` | constant | `0x70BBB` | `0x0BBB` | scalar | u8 le | `32.0*X` |  | Minimum engine speed to close the A/F regulation loop  ✓ |
| `c_lam_p_sum_ad` | constant | `0x70BBC` | `0x0BBC` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_lam_p_sum_ad_is` | constant | `0x70BBD` | `0x0BBD` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_lam_p_sum_diag` | constant | `0x70BBE` | `0x0BBE` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_lam_p_sum_is` | constant | `0x70BBF` | `0x0BBF` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_lam_sum_mv_mmv_clc` | constant | `0x70BC0` | `0x0BC0` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_lshpwm_min_diag` | constant | `0x70BC3` | `0x0BC3` | scalar | u8 le | `0.390625*X` |  |   ✓ |
| `c_n_lam_dly_p_max` | constant | `0x70BED` | `0x0BED` | scalar | u8 le | `32.0*X` |  | Maximum N threshold for activation P-share  ✓ |
| `c_n_lam_dly_p_min` | constant | `0x70BEE` | `0x0BEE` | scalar | u8 le | `32.0*X` |  | Minimum engine speed threshold for activation P-share  ✓ |
| `c_n_max_cyl_lam` | constant | `0x70BF6` | `0x0BF6` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_nr_mes_vls_down` | constant | `0x70C2E` | `0x0C2E` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_nr_mes_vls_up` | constant | `0x70C2F` | `0x0C2F` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_nr_r_fac_max` | constant | `0x70C30` | `0x0C30` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_nr_r_ls_diag_mes` | constant | `0x70C31` | `0x0C31` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_nr_r_ls_down_mes` | constant | `0x70C32` | `0x0C32` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_nr_r_ls_up_mes` | constant | `0x70C33` | `0x0C33` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_o2_cat_mv_dif_max` | constant | `0x70C34` | `0x0C34` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_o2_cat_mv_max` | constant | `0x70C35` | `0x0C35` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_o2_cat_mv_min` | constant | `0x70C36` | `0x0C36` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_obd_vb_min` | constant | `0x70C38` | `0x0C38` | scalar | u8 le | `0.10196078*X` |  |   ✓ |
| `c_r_fac_max` | constant | `0x70C4B` | `0x0C4B` | scalar | u8 le | `0.1*X` |  |   ✓ |
| `c_r_ls_cur_tco_min` | constant | `0x70C4C` | `0x0C4C` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_sum_diagcps_max` | constant | `0x70C5D` | `0x0C5D` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_sum_end_p_ramp` | constant | `0x70C61` | `0x0C61` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_sum_max_ld` | constant | `0x70C64` | `0x0C64` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_sum_r_ls_mes_diag` | constant | `0x70C69` | `0x0C69` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_sum_vls_cat_diag_min` | constant | `0x70C71` | `0x0C71` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_t_cur_dly_ls_down` | constant | `0x70C7F` | `0x0C7F` | scalar | u8 le | `0.001003937*X-0.0000039370079` |  |   ✓ |
| `c_t_cur_dly_ls_up` | constant | `0x70C80` | `0x0C80` | scalar | u8 le | `0.001003937*X-0.0000039370079` |  |   ✓ |
| `c_t_cur_on_down_ls` | constant | `0x70C81` | `0x0C81` | scalar | u8 le | `0.001*X` |  |   ✓ |
| `c_t_cur_on_up_ls` | constant | `0x70C82` | `0x0C82` | scalar | u8 le | `0.001*X` |  |   ✓ |
| `c_t_diagcps_maf` | constant | `0x70C85` | `0x0C85` | scalar | u8 le | `0.1*X000` |  |   ✓ |
| `c_t_diagcps_n_2` | constant | `0x70C86` | `0x0C86` | scalar | u8 le | `0.1*X0` |  |   ✓ |
| `c_t_diagcps_n_3` | constant | `0x70C87` | `0x0C87` | scalar | u8 le | `0.02*X+0.00000000039370078` |  |   ✓ |
| `c_t_dly_diagcps` | constant | `0x70C8A` | `0x0C8A` | scalar | u8 le | `0.1*X00` |  |   ✓ |
| `c_t_lsh_max` | constant | `0x70CA0` | `0x0CA0` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_t_max_lam_ld` | constant | `0x70CA3` | `0x0CA3` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_tco_lsh` | constant | `0x70CED` | `0x0CED` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tco_min_diagcps` | constant | `0x70CFC` | `0x0CFC` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tco_min_vls_eol` | constant | `0x70D0E` | `0x0D0E` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tco_vls_down_diag_min` | constant | `0x70D29` | `0x0D29` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_toil_min_cyl_lam` | constant | `0x70D59` | `0x0D59` | scalar | u8 le | `0.79607843*X-48.0` |  |   ✓ |
| `c_vls_afl_down_ready` | constant | `0x70D96` | `0x0D96` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_afl_eol` | constant | `0x70D97` | `0x0D97` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_afl_ready_sa_diag` | constant | `0x70D98` | `0x0D98` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_afl_up_ready` | constant | `0x70D99` | `0x0D99` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_afr_down_ready` | constant | `0x70D9A` | `0x0D9A` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_afr_eol` | constant | `0x70D9B` | `0x0D9B` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_afr_ready_sa_diag` | constant | `0x70D9C` | `0x0D9C` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_afr_up_ready` | constant | `0x70D9D` | `0x0D9D` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_bol_open_diag` | constant | `0x70D9E` | `0x0D9E` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_bol_open_down_diag` | constant | `0x70D9F` | `0x0D9F` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_cat_cycnr_max` | constant | `0x70DA0` | `0x0DA0` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_vls_cat_min_diag` | constant | `0x70DA1` | `0x0DA1` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_cat_min_puc_diag` | constant | `0x70DA2` | `0x0DA2` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_crlc` | constant | `0x70DA3` | `0x0DA3` | scalar | u8 le | `0.00098039216*X` |  | Correlation factor for VLS_MMV_MAX_i and VLS_MMV_MIN_i calculation  ✓ |
| `c_vls_dif_cat_diag_min` | constant | `0x70DA8` | `0x0DA8` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_dif_max_cyl_lam` | constant | `0x70DA9` | `0x0DA9` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_dif_max_min_diag` | constant | `0x70DAA` | `0x0DAA` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_down_dly_puc_max` | constant | `0x70DAB` | `0x0DAB` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_down_thd_afl_diag` | constant | `0x70DAC` | `0x0DAC` | scalar | u8 le | `0.0048814229*X+0.00011857708` |  |   ✓ |
| `c_vls_down_thd_afr_diag` | constant | `0x70DAD` | `0x0DAD` | scalar | u8 le | `0.0048814229*X+0.00011857708` |  |   ✓ |
| `c_vls_hst_dly_max_down` | constant | `0x70DAE` | `0x0DAE` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_hys` | constant | `0x70DAF` | `0x0DAF` | scalar | u8 le | `0.01953125*X` |  |   ✓ |
| `c_vls_hys_cat` | constant | `0x70DB0` | `0x0DB0` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_ini_max` | constant | `0x70DB1` | `0x0DB1` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_ini_min` | constant | `0x70DB2` | `0x0DB2` | scalar | u8 le | `0.005*X` |  | Initialization of VLS_MMV_MAX_i, VLS_MMV_MIN_i, VLS_BOL_i, VLS_TOL_i depending on coolant temperature threshold  ✓ |
| `c_vls_lam_afl` | constant | `0x70DB3` | `0x0DB3` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_lam_afr` | constant | `0x70DB4` | `0x0DB4` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_max_cycnr` | constant | `0x70DB5` | `0x0DB5` | scalar | u8 le | `10.0*X` |  |   ✓ |
| `c_vls_max_cycnr_afr` | constant | `0x70DB6` | `0x0DB6` | scalar | u8 le | `20.0*X` |  |   ✓ |
| `c_vls_max_cyl_lam` | constant | `0x70DB7` | `0x0DB7` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_max_down_diag` | constant | `0x70DB8` | `0x0DB8` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_max_up_diag` | constant | `0x70DB9` | `0x0DB9` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_min_cyl_lam` | constant | `0x70DBA` | `0x0DBA` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_min_diag` | constant | `0x70DBB` | `0x0DBB` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_min_down_diag` | constant | `0x70DBC` | `0x0DBC` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_mmv_hys` | constant | `0x70DBD` | `0x0DBD` | scalar | u8 le | `0.005*X` |  | Hysteresis for VLS_TOL_i and VLS_BOL_i calculation  ✓ |
| `c_vls_tol_open_diag` | constant | `0x70DBF` | `0x0DBF` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_vls_tol_open_down_diag` | constant | `0x70DC0` | `0x0DC0` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_lam_mv_dif_cp_lam_is` | constant | `0x70E62` | `0x0E62` | scalar | s16 le | `0.0015258789*X` |  |   ✓ |
| `c_lam_mv_dif_max_cp_1` | constant | `0x70E64` | `0x0E64` | scalar | s16 le | `0.0015258789*X` |  |   ✓ |
| `c_t_dly_ad_diag_max` | constant | `0x70E78` | `0x0E78` | scalar | s16 le | `0.019531548*X-0.010234226` |  |   ✓ |
| `c_t_dly_ad_diag_min` | constant | `0x70E7A` | `0x0E7A` | scalar | s16 le | `0.019531548*X-0.010234226` |  |   ✓ |
| `c_t_dly_i_max` | constant | `0x70EAA` | `0x0EAA` | scalar | s32 le | `0.00000029802322*X-0.0000001509884` |  | Maximum limit of I-share  ✓ |
| `c_t_dly_i_min` | constant | `0x70EAE` | `0x0EAE` | scalar | s32 le | `0.00000029802322*X-0.0000001509884` |  | Minimum limit of I-share  ✓ |
| `id_lam_tco_min__tco_st` | table | `0x75C9C` | `0x5C9C` | 6 | u8 le | `0.75*X-48.0` | Y: `ldpm_tco_st_8` |   ✓ |
| `id_t_max_ls__tco_st` | table | `0x75E5D` | `0x5E5D` | 6 | u8 le | `1.0*X` | Y: `ldpm_tco_st_8` |   ✓ |
| `id_vls_down_crlc__maf_kgh` | table | `0x75F91` | `0x5F91` | 4 | u8 le | `0.00390625*X` | Y: `ldp_maf_kgh__vls_down_crlc` |   ✓ |
| `ip_fac_cyc_ratio_1_cyl_lam__vls_` | table | `0x7679E` | `0x679E` | 6 | u8 le | `0.0078125*X` | Y: `ldp_vls_cyc_ratio_mv_1__fac_frq_` |   ✓ |
| `ip_fac_cyc_ratio_2_cyl_lam__vls_` | table | `0x767A4` | `0x67A4` | 6 | u8 le | `0.0078125*X` | Y: `ldp_vls_cyc_ratio_mv_2__fac_frq_` |   ✓ |
| `ip_fac_lam_pu__tco` | table | `0x76A6B` | `0x6A6B` | 3 | u8 le | `0.00390625*X` | Y: `ldp_tco__fac_lam_pu` |   ✓ |
| `ip_fac_maf_1_cyl_lam__maf_kgh` | table | `0x76A78` | `0x6A78` | 6 | u8 le | `0.0078125*X` | Y: `ldp_maf_kgh__fac_maf_1_cyl_lam` |   ✓ |
| `ip_fac_maf_2_cyl_lam__maf_kgh` | table | `0x76A7E` | `0x6A7E` | 6 | u8 le | `0.0078125*X` | Y: `ldp_maf_kgh__fac_maf_2_cyl_lam` |   ✓ |
| `ip_lam_i_1__n__maf` | table | `0x77870` | `0x7870` | 8 × 8 | u8 le | `0.0039062204*X` | X: `ldpm_maf_4`, Y: `ldpm_n_7` |   ✓ |
| `ip_lam_i_2__n__maf` | table | `0x778B0` | `0x78B0` | 8 × 8 | u8 le | `0.0039062204*X` | X: `ldpm_maf_4`, Y: `ldpm_n_7` |   ✓ |
| `ip_lam_i_is_1__n__maf` | table | `0x778F0` | `0x78F0` | 2 × 2 | u8 le | `0.0039062204*X` | X: `ldpm_maf_20`, Y: `ldpm_n_20` |   ✓ |
| `ip_lam_i_is_2__n__maf` | table | `0x778F4` | `0x78F4` | 2 × 2 | u8 le | `0.0039062204*X` | X: `ldpm_maf_20`, Y: `ldpm_n_20` |   ✓ |
| `ip_lam_neg_p__n__maf` | table | `0x778F8` | `0x78F8` | 8 × 8 | u8 le | `0.0039062204*X` | X: `ldpm_maf_4`, Y: `ldpm_n_7` | Basic value of TI_LAM proportional component out of idle during transition lambda > 1 (Lean) --> lambda &lt; 1 (Rich)  ✓ |
| `ip_lam_neg_p_is__n__maf` | table | `0x77938` | `0x7938` | 2 × 2 | u8 le | `0.0039062204*X` | X: `ldpm_maf_20`, Y: `ldpm_n_20` |   ✓ |
| `ip_lam_pos_p__n__maf` | table | `0x7793C` | `0x793C` | 8 × 8 | u8 le | `0.0039062204*X` | X: `ldpm_maf_4`, Y: `ldpm_n_7` | Basic value of TI_LAM proportional component out of idle during transition lambda &lt; 1 (Rich) --> lambda > 1 (Lean)  ✓ |
| `ip_lam_pos_p_is__n__maf` | table | `0x7797C` | `0x797C` | 2 × 2 | u8 le | `0.0039062204*X` | X: `ldpm_maf_20`, Y: `ldpm_n_20` |   ✓ |
| `ip_lshpwm__temp_mmv_sub_ex_x_i` | table | `0x779C6` | `0x79C6` | 6 | u8 le | `0.390625*X` | Y: `ldp_temp_mmv_sub_ex_x_i__lshpwm` |   ✓ |
| `ip_maf_max_cyl_lam__n` | table | `0x779FC` | `0x79FC` | 6 | u8 le | `5.4470588*X` | Y: `ldpm_n_15` |   ✓ |
| `ip_maf_max_cyl_lam_ad__n` | table | `0x77A02` | `0x7A02` | 6 | u8 le | `5.4470588*X` | Y: `ldpm_n_15` |   ✓ |
| `ip_maf_min_cyl_lam__n` | table | `0x77A88` | `0x7A88` | 6 | u8 le | `5.4470588*X` | Y: `ldpm_n_15` |   ✓ |
| `ip_maf_min_cyl_lam_ad__n` | table | `0x77A8E` | `0x7A8E` | 6 | u8 le | `5.4470588*X` | Y: `ldpm_n_15` |   ✓ |
| `ip_o2_cat_1__vls_down_1` | table | `0x77CC3` | `0x7CC3` | 6 | u8 le | `0.00390625*X` | Y: `ldpm_vls_down_1` |   ✓ |
| `ip_o2_cat_2__vls_down_2` | table | `0x77CC9` | `0x7CC9` | 6 | u8 le | `0.00390625*X` | Y: `ldpm_vls_down_1` |   ✓ |
| `ip_o2_cat_int_max__vls_cat_o2_su` | table | `0x77CCF` | `0x7CCF` | 6 | u8 le | `0.00390625*X` | Y: `ldp_vls_cat_o2_sum__o2_cat_int_m` |   ✓ |
| `ip_t_on_dew_down__tam_dew` | table | `0x7829D` | `0x829D` | 6 | u8 le | `0.00390625*X` | Y: `ldp_tam_dew_down__t_on_dew_down` |   ✓ |
| `ip_t_on_dew_up__tam_dew` | table | `0x782A3` | `0x82A3` | 6 | u8 le | `0.00390625*X` | Y: `ldp_tam_dew_up__t_on_dew_up` |   ✓ |
| `ip_t_vls_cyc_afl_max__n__maf` | table | `0x78371` | `0x8371` | 8 × 8 | u8 le | `20.0*X` | X: `ldpm_maf_13`, Y: `ldpm_n_32_1` |   ✓ |
| `ip_t_vls_cyc_afr_max__n__maf` | table | `0x783B1` | `0x83B1` | 8 × 8 | u8 le | `20.0*X` | X: `ldpm_maf_13`, Y: `ldpm_n_32_1` |   ✓ |
| `ip_t_vls_cycnr_afl_max__n__maf` | table | `0x783F1` | `0x83F1` | 8 × 8 | u8 le | `10.0*X` | X: `ldpm_maf_13`, Y: `ldpm_n_32_1` |   ✓ |
| `ip_t_vls_cycnr_afr_max__n__maf` | table | `0x78431` | `0x8431` | 8 × 8 | u8 le | `10.0*X` | X: `ldpm_maf_13`, Y: `ldpm_n_32_1` |   ✓ |
| `ip_vls_cat_max_cycnr__maf_kgh` | table | `0x79161` | `0x9161` | 8 | u8 le | `20.0*X` | Y: `ldp_maf_kgh__vls_cat_max_cycnr` |   ✓ |
| `ip_vls_dif_val__n__maf` | table | `0x79169` | `0x9169` | 8 × 8 | u8 le | `0.0039215686*X` | X: `ldp_maf__vls_dif_val`, Y: `ldpm_n_12` |   ✓ |
| `ip_vls_sp_dly__n__maf` | table | `0x791A9` | `0x91A9` | 8 × 8 | u8 le | `0.005*X` | X: `ldpm_maf_4`, Y: `ldpm_n_7` | Setpoint for downstream fuel trim controller  ✓ |
| `id_o2_int_max_at__n__maf` | table | `0x7927A` | `0x927A` | 6 × 6 | u16 le | `0.0078124999*X` | X: `ldp_maf__o2_int_max_at`, Y: `ldp_n__o2_int_max_at` |   ✓ |
| `id_o2_int_max_mt__n__maf` | table | `0x792C2` | `0x92C2` | 6 × 6 | u16 le | `0.0078124999*X` | X: `ldp_maf__o2_int_max_at`, Y: `ldp_n__o2_int_max_at` |   ✓ |
| `ip_cps_dif_map__n__maf_cor` | table | `0x7987C` | `0x987C` | 10 × 12 | u16 le | `0.000015258789*X` | X: `ldpm_maf_add_cor_1`, Y: `ldpm_n_32_7` |   ✓ |
| `ip_cps_vb_add__vb` | table | `0x7996C` | `0x996C` | 8 | u16 le | `0.024414063*X-50.0` | Y: `ldpm_vb_1` |   ✓ |
| `ip_crlc_dec_up_1__n__maf` | table | `0x799BC` | `0x99BC` | 8 × 8 | u16 le | `0.000015259022*X` | X: `ldpm_maf_17`, Y: `ldpm_n_17` |   ✓ |
| `ip_crlc_dec_up_2__n__maf` | table | `0x79A3C` | `0x9A3C` | 8 × 8 | u16 le | `0.000015259022*X` | X: `ldpm_maf_17`, Y: `ldpm_n_17` |   ✓ |
| `ip_crlc_dly_i__maf_kgh` | table | `0x79ABC` | `0x9ABC` | 6 | u16 le | `0.000015258789*X` | Y: `ldpm_maf_kgh_3` |   ✓ |
| `ip_crlc_inc_up_1__n__maf` | table | `0x79AD8` | `0x9AD8` | 8 × 8 | u16 le | `0.000015259022*X` | X: `ldpm_maf_17`, Y: `ldpm_n_17` |   ✓ |
| `ip_crlc_inc_up_2__n__maf` | table | `0x79B58` | `0x9B58` | 8 × 8 | u16 le | `0.000015259022*X` | X: `ldpm_maf_17`, Y: `ldpm_n_17` |   ✓ |
| `ip_crlc_wall_dec_up_1__n__maf` | table | `0x79C18` | `0x9C18` | 8 × 8 | u16 le | `0.000015259022*X` | X: `ldpm_maf_17`, Y: `ldpm_n_17` |   ✓ |
| `ip_crlc_wall_dec_up_2__n__maf` | table | `0x79C98` | `0x9C98` | 8 × 8 | u16 le | `0.000015259022*X` | X: `ldpm_maf_17`, Y: `ldpm_n_17` |   ✓ |
| `ip_crlc_wall_inc_up_1__n__maf` | table | `0x79D18` | `0x9D18` | 8 × 8 | u16 le | `0.000015259022*X` | X: `ldpm_maf_17`, Y: `ldpm_n_17` |   ✓ |
| `ip_crlc_wall_inc_up_2__n__maf` | table | `0x79D98` | `0x9D98` | 8 × 8 | u16 le | `0.000015259022*X` | X: `ldpm_maf_17`, Y: `ldpm_n_17` |   ✓ |
| `ip_dly_cyl_lam__n__maf` | table | `0x79E78` | `0x9E78` | 8 × 8 | u16 le | `0.375*X` | X: `ldp_maf__dly_cyl_lam`, Y: `ldpm_n_12` |   ✓ |
| `ip_fac_dly_p__maf_kgh` | table | `0x7A0C4` | `0xA0C4` | 6 | u16 le | `0.000061035157*X` | Y: `ldpm_maf_kgh_3` |   ✓ |
| `ip_fac_lam_dly__n__maf` | table | `0x7A180` | `0xA180` | 8 × 8 | u16 le | `0.000030517585*X` | X: `ldpm_maf_4`, Y: `ldpm_n_7` | Normalization factor for total LAM -P-jump delay time regarding engine load and speed conditions  ✓ |
| `ip_lam_cp__n__maf_cor` | table | `0x7A91C` | `0xA91C` | 10 × 12 | u16 le | `0.000015258787*X+0.000000041213453` | X: `ldpm_maf_add_cor_1`, Y: `ldpm_n_32_7` | Weighting factor for the injection time correction LAM_TRA  ✓ |
| `ip_lam_dif_max_cp__n__maf` | table | `0x7AA0C` | `0xAA0C` | 5 × 5 | u16 le | `0.0015258512*X+0.00056746532` | X: `ldp_maf__lam_dif_max_cp`, Y: `ldp_n_32__lam_dif_max_cp` | LAM_DIF_CP high threshold in RAMP mode for LEARNING mode  ✓ |
| `ip_lam_tra_lgrd__maf_kgh` | table | `0x7AA3E` | `0xAA3E` | 8 | u16 le | `0.000015258787*X+0.000000041213453` | Y: `ldpm_maf_kgh_1` | Gradient limitation for LAM_TRA  ✓ |
| `ip_lamb_up_cat_sa__maf_cyl__teg` | table | `0x7AA6E` | `0xAA6E` | 8 × 8 | u16 le | `0.000030517585*X` | X: `ldp_maf_cyl__lamp_up_cat_sa`, Y: `ldp_teg__lamp_up_cat_sa` |   ✓ |
| `ip_maf_lam_cat_max__n` | table | `0x7AD3A` | `0xAD3A` | 6 | u16 le | `0.021194781*X` | Y: `ldpm_n_32_29` |   ✓ |
| `ip_maf_lam_cat_min__n` | table | `0x7AD46` | `0xAD46` | 6 | u16 le | `0.021194781*X` | Y: `ldpm_n_32_29` |   ✓ |
| `ip_maf_lam_dly_i_max__n` | table | `0x7AD52` | `0xAD52` | 6 | u16 le | `0.021194781*X` | Y: `ldpm_n_32_21` | Maximum MAF threshold for activation I-share  ✓ |
| `ip_maf_lam_dly_i_min__n` | table | `0x7AD5E` | `0xAD5E` | 6 | u16 le | `0.021194781*X` | Y: `ldpm_n_32_21` | Minimum MAF threshold for activation I-share  ✓ |
| `ip_t_dly_hst__maf_kgh` | table | `0x7BD74` | `0xBD74` | 8 | u16 le | `0.000078120613*X-1.2799` | Y: `ldpm_maf_kgh_6` |   ✓ |
| `ip_t_dly_i__vls_dif_dly_i` | table | `0x7BD84` | `0xBD84` | 12 | u16 le | `0.019531548*X-640.02` | Y: `ldpm_vls_dif_dly_i_1` |   ✓ |
| `ip_t_dly_p__vls_dif_dly_i` | table | `0x7BD9C` | `0xBD9C` | 12 | u16 le | `0.019531548*X-640.02` | Y: `ldpm_vls_dif_dly_i_1` |   ✓ |
