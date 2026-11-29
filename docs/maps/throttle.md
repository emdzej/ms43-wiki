# Throttle

225 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_maf_dif_tps_diag` | constant | `0x7072E` | `0x072E` | scalar | u16 le | `0.000015258789*X` |  | Normalisation factor for deviation between throttle position and engine load  ✓ |
| `c_mtcpwm_i_add` | constant | `0x7078C` | `0x078C` | scalar | u16 le | `0.0030518509*X` |  |   ✓ |
| `c_mtcpwm_pi_max_diag` | constant | `0x7078E` | `0x078E` | scalar | u16 le | `0.0030518509*X` |  | Diagnosis threshold for throttle postion controller  ✓ |
| `c_pvs_av_bls_not_plaus` | constant | `0x707D4` | `0x07D4` | scalar | u16 le | `0.0018310552*X` |  | Pedal position in case of an accelerator/brake pedal implausibility  ✓ |
| `c_pvs_av_bls_not_plaus_lgrd` | constant | `0x707D6` | `0x07D6` | scalar | u16 le | `0.0018310552*X` |  | Change limitation of accelerator pedal position in case of an accelerator/brake pedal implausibility  ✓ |
| `c_pvs_av_bls_plaus` | constant | `0x707D8` | `0x07D8` | scalar | u16 le | `0.0018310552*X` |  |   ✓ |
| `c_pvs_av_bls_plaus_hys` | constant | `0x707DA` | `0x07DA` | scalar | u16 le | `0.0018310552*X` |  |   ✓ |
| `c_pvs_av_bol_at` | constant | `0x707DC` | `0x07DC` | scalar | u16 le | `0.0018310547*X` |  |   ✓ |
| `c_pvs_av_bol_mt` | constant | `0x707DE` | `0x07DE` | scalar | u16 le | `0.0018310547*X` |  |   ✓ |
| `c_pvs_av_bol_ssg` | constant | `0x707E0` | `0x07E0` | scalar | u16 le | `0.0018310547*X` |  |   ✓ |
| `c_pvs_av_grd_max_rpl` | constant | `0x707E2` | `0x07E2` | scalar | u16 le | `0.0018310547*X` |  | Maximum gradient change of the accelerator pedal input for activation of accelerator pedal input correction  ✓ |
| `c_pvs_av_hys_bls_bts_plaus` | constant | `0x707E4` | `0x07E4` | scalar | u16 le | `0.0018310552*X` |  | Hysteresis threshold for detection of a constant accelerator pedal input  ✓ |
| `c_pvs_av_low_n` | constant | `0x707E6` | `0x07E6` | scalar | u16 le | `0.0018310552*X` |  |   ✓ |
| `c_pvs_av_pvs_bls_bts_plaus` | constant | `0x707E8` | `0x07E8` | scalar | u16 le | `0.0018310552*X` |  | Minimum accelerator pedal input for detection of implausible accelerator/brake pedal input  ✓ |
| `c_pvs_av_tol_at` | constant | `0x707EA` | `0x07EA` | scalar | u16 le | `0.0018310547*X` |  |   ✓ |
| `c_pvs_av_tol_mt` | constant | `0x707EC` | `0x07EC` | scalar | u16 le | `0.0018310547*X` |  |   ✓ |
| `c_pvs_av_tol_ssg` | constant | `0x707EE` | `0x07EE` | scalar | u16 le | `0.0018310547*X` |  |   ✓ |
| `c_pvs_cor_bol_at` | constant | `0x707F0` | `0x07F0` | scalar | u16 le | `0.0018310547*X` |  |   ✓ |
| `c_pvs_cor_bol_mt` | constant | `0x707F2` | `0x07F2` | scalar | u16 le | `0.0018310547*X` |  |   ✓ |
| `c_pvs_cor_bol_ssg` | constant | `0x707F4` | `0x07F4` | scalar | u16 le | `0.0018310547*X` |  |   ✓ |
| `c_pvs_cor_max_rpl` | constant | `0x707F6` | `0x07F6` | scalar | u16 le | `0.0018310547*X` |  | Maximum allowed accelerator input for accelerator input correction  ✓ |
| `c_pvs_grd_dly_er` | constant | `0x707F8` | `0x07F8` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  |   ✓ |
| `c_pvs_grd_gen` | constant | `0x707FA` | `0x07FA` | scalar | u16 le | `0.045593957*X` |  |   ✓ |
| `c_pvs_grd_gen_ssg` | constant | `0x707FC` | `0x07FC` | scalar | u16 le | `0.045593957*X` |  |   ✓ |
| `c_pvs_grd_sum_dly_max` | constant | `0x70800` | `0x0800` | scalar | u16 le | `11.717647*X` |  |   ✓ |
| `c_pvs_grd_sum_dly_min` | constant | `0x70802` | `0x0802` | scalar | u16 le | `11.717647*X` |  |   ✓ |
| `c_pvs_grd_sum_max` | constant | `0x70804` | `0x0804` | scalar | u16 le | `11.717647*X` |  |   ✓ |
| `c_pvs_grd_sum_min` | constant | `0x70806` | `0x0806` | scalar | u16 le | `11.717647*X` |  |   ✓ |
| `c_pvs_hys_cru` | constant | `0x70808` | `0x0808` | scalar | u16 le | `0.0018310547*X` |  |   ✓ |
| `c_pvs_hys_wf` | constant | `0x7080A` | `0x080A` | scalar | u16 le | `0.0018310552*X` |  |   ✓ |
| `c_pvs_lgrd_cru` | constant | `0x7080C` | `0x080C` | scalar | u16 le | `0.0018310545*X` |  |   ✓ |
| `c_pvs_slop_1` | constant | `0x70812` | `0x0812` | scalar | u16 le | `0.0014648661*X` |  | Slope value of accelerator pedal value  ✓ |
| `c_pvs_slop_2` | constant | `0x70814` | `0x0814` | scalar | u16 le | `0.0014648661*X` |  | Slope value of accelerator pedal value  ✓ |
| `c_t_dec_low_n` | constant | `0x7086A` | `0x086A` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  |   ✓ |
| `c_t_dly_pvs_cor_rpl` | constant | `0x70890` | `0x0890` | scalar | u16 le | `0.01*X` |  | Delay before a new pedal input correction cycle can start  ✓ |
| `c_t_dly_tps_req_ltc` | constant | `0x7089C` | `0x089C` | scalar | u16 le | `0.01*X` |  |   ✓ |
| `c_t_mtcpwm_close_act_max` | constant | `0x708F0` | `0x08F0` | scalar | u16 le | `0.005*X` |  |   ✓ |
| `c_thr_is` | constant | `0x70946` | `0x0946` | scalar | u16 le | `0.0018310547*X` |  |   ✓ |
| `c_thr_is_hys` | constant | `0x70948` | `0x0948` | scalar | u16 le | `0.0018310547*X` |  |   ✓ |
| `c_tps_av_bol` | constant | `0x70976` | `0x0976` | scalar | u16 le | `0.0072941464*X` |  |   ✓ |
| `c_tps_av_tol_is_ad` | constant | `0x7097A` | `0x097A` | scalar | u16 le | `0.0018310545*X` |  |   ✓ |
| `c_tps_dif_max_diag` | constant | `0x7097C` | `0x097C` | scalar | u16 le | `0.0018310545*X` |  |   ✓ |
| `c_tps_iga_dif` | constant | `0x7097E` | `0x097E` | scalar | u16 le | `0.0018310545*X` |  |   ✓ |
| `c_tps_iga_dif_amt` | constant | `0x70980` | `0x0980` | scalar | u16 le | `0.0018310545*X` |  |   ✓ |
| `c_tps_iga_dif_lim` | constant | `0x70982` | `0x0982` | scalar | u16 le | `0.0018310552*X` |  |   ✓ |
| `c_tps_maf_crlc_dif` | constant | `0x70984` | `0x0984` | scalar | u16 le | `0.000015258789*X` |  |   ✓ |
| `c_tps_maf_dif_int_thd` | constant | `0x70986` | `0x0986` | scalar | u16 le | `0.021332113*X` |  |   ✓ |
| `c_tps_maf_dif_mmv_thd` | constant | `0x70988` | `0x0988` | scalar | u16 le | `0.021332113*X` |  |   ✓ |
| `c_tps_max` | constant | `0x7098A` | `0x098A` | scalar | u16 le | `0.0072941464*X` |  | Maximum mechanical opening angle of the throttle valve in degrees  ✓ |
| `c_tps_max_diag` | constant | `0x7098C` | `0x098C` | scalar | u16 le | `0.0072941464*X` |  | Maximum mechanical opening angle of the throttle valve in degrees during limp home operation  ✓ |
| `c_tps_req_ltc_min` | constant | `0x7098E` | `0x098E` | scalar | u16 le | `0.0072941464*X` |  |   ✓ |
| `c_tps_slop` | constant | `0x70990` | `0x0990` | scalar | u16 le | `0.00073243305*X` |  | Slope value of throttle position value  ✓ |
| `c_tps_sp_bol` | constant | `0x70992` | `0x0992` | scalar | u16 le | `0.0072941464*X` |  | Below this limit the closing velocity of the throttle position setpoint is limited by c_tps_sp_lgrd_stop  ✓ |
| `c_tps_sp_lgrd_stop` | constant | `0x70994` | `0x0994` | scalar | u16 le | `0.0072941464*X` |  | Maximum permitted gradient of throttle position setpoint near upper and lower stop position  ✓ |
| `c_tps_sp_lgrd_tot` | constant | `0x70996` | `0x0996` | scalar | u16 le | `0.0072941464*X` |  | Maximum permitted gradient of throttle position setpoint over the whole operating range  ✓ |
| `c_tps_sp_max` | constant | `0x7099A` | `0x099A` | scalar | u16 le | `0.0072941464*X` |  | Maximum throttle position setpoint  ✓ |
| `c_tps_sp_min` | constant | `0x7099C` | `0x099C` | scalar | u16 le | `0.0072941464*X` |  | Minimum throttle position setpoint  ✓ |
| `c_tps_sp_rst_chk` | constant | `0x7099E` | `0x099E` | scalar | u16 le | `0.0072941464*X` |  |   ✓ |
| `c_tps_sp_rst_chk_bas` | constant | `0x709A0` | `0x09A0` | scalar | u16 le | `0.0072941464*X` |  |   ✓ |
| `c_tps_sp_spr_chk_up` | constant | `0x709A2` | `0x09A2` | scalar | u16 le | `0.0072941464*X` |  |   ✓ |
| `c_tps_sp_stop_hys` | constant | `0x709A4` | `0x09A4` | scalar | u16 le | `0.0072941464*X` |  | Hysteresis for throttle setpoint when engine is stopped  ✓ |
| `c_tps_sp_stop_max` | constant | `0x709A6` | `0x09A6` | scalar | u16 le | `0.0072941464*X` |  | Throttle setpoint when engine stopped  ✓ |
| `c_tps_sp_tol` | constant | `0x709A8` | `0x09A8` | scalar | u16 le | `0.0072941464*X` |  | Above this limit the closing velocity of the throttle position setpoint is limited by c_tps_sp_lgrd_stop  ✓ |
| `c_v_pvs_grd_max` | constant | `0x709DE` | `0x09DE` | scalar | u16 le | `0.0048875855*X` |  |   ✓ |
| `c_v_pvs_min_diag_1` | constant | `0x709E0` | `0x09E0` | scalar | u16 le | `0.0048828125*X` |  | Minimum voltage for accelerator pedal sensor 1  ✓ |
| `c_v_pvs_min_diag_2` | constant | `0x709E2` | `0x09E2` | scalar | u16 le | `0.0048828125*X` |  | Minimum voltage for accelerator pedal sensor 2  ✓ |
| `c_v_pvs_min_diag_min_1` | constant | `0x709E4` | `0x09E4` | scalar | u16 le | `0.0048828125*X` |  | Upper diagnosis threshold for switching from faulty channel to error-free channel accelerator pedal sensor 1  ✓ |
| `c_v_pvs_min_diag_min_2` | constant | `0x709E6` | `0x09E6` | scalar | u16 le | `0.0048828125*X` |  | Upper diagnosis threshold for switching from faulty channel to error-free channel accelerator pedal sensor 2  ✓ |
| `c_v_tps_grd_max` | constant | `0x709E8` | `0x09E8` | scalar | u16 le | `0.0048828125*X` |  |   ✓ |
| `c_v_tps_max_diag_1` | constant | `0x709EA` | `0x09EA` | scalar | u16 le | `0.0048828125*X` |  | Maximum voltage for TPS sensor 1  ✓ |
| `c_v_tps_max_diag_2` | constant | `0x709EC` | `0x09EC` | scalar | u16 le | `0.0048828125*X` |  | Maximum voltage for TPS sensor 2  ✓ |
| `c_v_tps_min_diag_1` | constant | `0x709EE` | `0x09EE` | scalar | u16 le | `0.0048828125*X` |  | Minimum voltage for TPS sensor 1  ✓ |
| `c_v_tps_min_diag_2` | constant | `0x709F0` | `0x09F0` | scalar | u16 le | `0.0048828125*X` |  | Minimum voltage for TPS sensor 2  ✓ |
| `c_v_tps_ratio_hys` | constant | `0x709F2` | `0x09F2` | scalar | u16 le | `0.0048828125*X` |  |   ✓ |
| `c_vs_max_pvs_fac` | constant | `0x70A22` | `0x0A22` | scalar | u16 le | `0.0078124999*X` |  |   ✓ |
| `c_vs_max_pvs_fac_ssg` | constant | `0x70A24` | `0x0A24` | scalar | u16 le | `0.0078124999*X` |  |   ✓ |
| `c_vs_min_gear_1` | constant | `0x70A28` | `0x0A28` | scalar | u16 le | `0.0078124999*X` |  |   ✓ |
| `c_ctr_max_pvs_av_con` | constant | `0x70B3D` | `0x0B3D` | scalar | u8 le | `1.0*X` |  | Counter threshold value for constant pedal value recognition  ✓ |
| `c_ctr_max_pvs_bls_bts_plaus` | constant | `0x70B3E` | `0x0B3E` | scalar | u8 le | `1.0*X` |  | Counter threshold value for implausible accelerator/ brake pedal input recognition  ✓ |
| `c_maf_mes_max_stat` | constant | `0x70BD0` | `0x0BD0` | scalar | u8 le | `5.4470588*X` |  |   ✓ |
| `c_mtcpwm_add_fil` | constant | `0x70BDE` | `0x0BDE` | scalar | u8 le | `0.00390625*X` |  | Throttle position controller filter parameter  ✓ |
| `c_n_max_tps_ad` | constant | `0x70C0C` | `0x0C0C` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_pvs_bls_bts_plaus` | constant | `0x70C1F` | `0x0C1F` | scalar | u8 le | `32.0*X` |  | Minimum engine speed for detection of implausible accelerator/brake pedal input  ✓ |
| `c_pvs_grd_bol_rpl` | constant | `0x70C3F` | `0x0C3F` | scalar | u8 le | `11.717647*X` |  | Accelerator pedal threshold for strong or smooth acceleration detection in case of restart fuel feed at part load  ✓ |
| `c_pvs_grd_dec` | constant | `0x70C40` | `0x0C40` | scalar | u8 le | `11.717647*X` |  |   ✓ |
| `c_pvs_grd_dec_dly` | constant | `0x70C41` | `0x0C41` | scalar | u8 le | `11.717647*X` |  |   ✓ |
| `c_pvs_grd_dec_dly_sum` | constant | `0x70C42` | `0x0C42` | scalar | u8 le | `0.1*X` |  |   ✓ |
| `c_pvs_grd_dec_sum` | constant | `0x70C43` | `0x0C43` | scalar | u8 le | `0.02*X` |  |   ✓ |
| `c_pvs_grd_lam_pu` | constant | `0x70C44` | `0x0C44` | scalar | u8 le | `11.717647*X` |  |   ✓ |
| `c_t_bts_plaus_max` | constant | `0x70C74` | `0x0C74` | scalar | u8 le | `0.1*X` |  |   ✓ |
| `c_t_etc_predrive` | constant | `0x70C96` | `0x0C96` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_t_is_pvs_err` | constant | `0x70C9B` | `0x0C9B` | scalar | u8 le | `0.0099999998*X` |  |   ✓ |
| `c_t_max_tps_ad` | constant | `0x70CA6` | `0x0CA6` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_t_max_tps_sp_rst_chk` | constant | `0x70CA8` | `0x0CA8` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_t_min_etc` | constant | `0x70CAA` | `0x0CAA` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_t_mtc_isa_off` | constant | `0x70CAE` | `0x0CAE` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_t_mtcpwm_pi_diag` | constant | `0x70CAF` | `0x0CAF` | scalar | u8 le | `0.0099999998*X` |  |   ✓ |
| `c_t_mtcpwm_pi_diag_cur_off` | constant | `0x70CB0` | `0x0CB0` | scalar | u8 le | `0.0099999998*X` |  |   ✓ |
| `c_t_pvs_fac_cs` | constant | `0x70CB7` | `0x0CB7` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_t_pvs_fac_cs_ssg` | constant | `0x70CB8` | `0x0CB8` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_t_pvs_fac_shift` | constant | `0x70CB9` | `0x0CB9` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_t_pvs_fac_shift_ssg` | constant | `0x70CBA` | `0x0CBA` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_t_pvs_grd_min_aj` | constant | `0x70CBB` | `0x0CBB` | scalar | u8 le | `0.1*X000` |  |   ✓ |
| `c_t_tps_ad_hys` | constant | `0x70CC9` | `0x0CC9` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_t_tps_dif_diag` | constant | `0x70CCA` | `0x0CCA` | scalar | u8 le | `0.0099999998*X` |  |   ✓ |
| `c_t_tps_dif_int` | constant | `0x70CCB` | `0x0CCB` | scalar | u8 le | `0.0099999998*X` |  |   ✓ |
| `c_tco_max_tps_ad` | constant | `0x70CF5` | `0x0CF5` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tco_min_tps_ad` | constant | `0x70D0C` | `0x0D0C` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_thr_min_maf_diag` | constant | `0x70D32` | `0x0D32` | scalar | u8 le | `0.46862745*X` |  |   ✓ |
| `c_tia_min_tps_ad` | constant | `0x70D48` | `0x0D48` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tps_sp_bol_lgrd` | constant | `0x70D64` | `0x0D64` | scalar | u8 le | `0.0072941451*X+0.0000000049212598` |  | Change limitation for stopping the lower position  ✓ |
| `c_tps_sp_rst_chk_hys` | constant | `0x70D65` | `0x0D65` | scalar | u8 le | `0.0072941451*X+0.0000000049212598` |  |   ✓ |
| `c_tps_sp_rst_chk_lgrd` | constant | `0x70D66` | `0x0D66` | scalar | u8 le | `0.0072941451*X+0.0000000049212598` |  |   ✓ |
| `c_v_pvs_hys_fil` | constant | `0x70D6F` | `0x0D6F` | scalar | u8 le | `0.0048828125*X` |  |   ✓ |
| `c_v_pvs_max_diag_1` | constant | `0x70D70` | `0x0D70` | scalar | u8 le | `0.01953125*X` |  | Maximum voltage for accelerator pedal sensor 1  ✓ |
| `c_v_pvs_max_diag_2` | constant | `0x70D71` | `0x0D71` | scalar | u8 le | `0.01953125*X` |  | Maximum voltage for accelerator pedal sensor 2  ✓ |
| `c_v_pvs_ofs_1` | constant | `0x70D72` | `0x0D72` | scalar | u8 le | `0.0048828125*X` |  |   ✓ |
| `c_v_pvs_ofs_2` | constant | `0x70D73` | `0x0D73` | scalar | u8 le | `0.0048828125*X` |  |   ✓ |
| `c_v_pvs_thd_hys_kd` | constant | `0x70D74` | `0x0D74` | scalar | u8 le | `0.01953125*X` |  |   ✓ |
| `c_v_pvs_thd_kd` | constant | `0x70D75` | `0x0D75` | scalar | u8 le | `0.01953125*X` |  |   ✓ |
| `c_v_tps_ad_bol_ini_1` | constant | `0x70D76` | `0x0D76` | scalar | u8 le | `0.01953125*X` |  |   ✓ |
| `c_v_tps_ad_bol_ini_2` | constant | `0x70D77` | `0x0D77` | scalar | u8 le | `0.01953125*X` |  |   ✓ |
| `c_v_tps_ad_hys` | constant | `0x70D78` | `0x0D78` | scalar | u8 le | `0.0048828125*X` |  |   ✓ |
| `c_v_tps_ad_win_2_bol` | constant | `0x70D79` | `0x0D79` | scalar | u8 le | `0.009765625*X` |  |   ✓ |
| `c_v_tps_ad_win_bol` | constant | `0x70D7A` | `0x0D7A` | scalar | u8 le | `0.009765625*X` |  |   ✓ |
| `c_v_tps_sp_bol_1` | constant | `0x70D7D` | `0x0D7D` | scalar | u8 le | `0.01953125*X` |  |   ✓ |
| `c_v_tps_sp_bol_2` | constant | `0x70D7E` | `0x0D7E` | scalar | u8 le | `0.01953125*X` |  |   ✓ |
| `c_vb_min_mtc_ctl_diag` | constant | `0x70D8D` | `0x0D8D` | scalar | u8 le | `0.10196078*X` |  |   ✓ |
| `c_vb_min_mtc_dr_diag` | constant | `0x70D8E` | `0x0D8E` | scalar | u8 le | `0.10196078*X` |  |   ✓ |
| `c_vb_min_tps_ad` | constant | `0x70D92` | `0x0D92` | scalar | u8 le | `0.10196078*X` |  |   ✓ |
| `c_vcc_dif_poti` | constant | `0x70D95` | `0x0D95` | scalar | u8 le | `0.039215686*X` |  |   ✓ |
| `c_vs_max_tps_ad` | constant | `0x70DDF` | `0x0DDF` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_vs_pvs_bls_bts_plaus` | constant | `0x70DED` | `0x0DED` | scalar | u8 le | `1.0*X` |  | Minimum vehicle speed for detection of implausible accelerator/brake pedal input  ✓ |
| `c_mtcpwm_close` | constant | `0x70E66` | `0x0E66` | scalar | s16 le | `0.0030517578*X-0.0000000010937669` |  | Closing duty cycle for the throttle postion controller  ✓ |
| `c_mtcpwm_close_max` | constant | `0x70E68` | `0x0E68` | scalar | s16 le | `0.0030517578*X-0.0000000010937669` |  | Duty cycle limitation at bottom mechanical limit for throttle position controller  ✓ |
| `c_mtcpwm_hys` | constant | `0x70E6A` | `0x0E6A` | scalar | s16 le | `0.0030518509*X` |  | Hysteresis to prevent throttle position controller switching according to voltage changes  ✓ |
| `c_mtcpwm_i_ini` | constant | `0x70E6C` | `0x0E6C` | scalar | s16 le | `0.0030517578*X-0.0000000010937669` |  | Initialization value of throttle position controller I component  ✓ |
| `c_mtcpwm_i_max_neg` | constant | `0x70E6E` | `0x0E6E` | scalar | s16 le | `0.0030517578*X-0.0000000010937669` |  | Limitation of decreasing I-share for the throttle position controller  ✓ |
| `c_mtcpwm_i_max_pos` | constant | `0x70E70` | `0x0E70` | scalar | s16 le | `0.0030517578*X-0.0000000010937669` |  | Limitation of increasing I-share for the throttle position controller  ✓ |
| `c_tps_sp_ctl_max` | constant | `0x70E8A` | `0x0E8A` | scalar | s16 le | `0.0072941464*X` |  |   ✓ |
| `c_tps_slop_mon` | constant | `0x712D0` | `0x12D0` | scalar | u16 le | `0.011764706*X` |  | Slope value of throttle position value used during system monitoring  ✓ |
| `c_v_pvs_is_thd_1_mon` | constant | `0x712D2` | `0x12D2` | scalar | u16 le | `0.0048828125*X` |  | System monitoring threshold for accelerator pedal sensor 1 during idle  ✓ |
| `c_v_pvs_is_thd_2_mon` | constant | `0x712D4` | `0x12D4` | scalar | u16 le | `0.0048828125*X` |  | System monitoring threshold for accelerator pedal sensor 2 during idle  ✓ |
| `c_n_tps_min_diag_mon` | constant | `0x712F6` | `0x12F6` | scalar | u8 le | `32.0*X` |  | Minimum engine speed for diagnosis of TPS ratio error  ✓ |
| `c_pv_pvs_slop_mon` | constant | `0x712F7` | `0x12F7` | scalar | u8 le | `0.0094117647*X` |  | Slope value of accelerator pedal value used during system monitoring  ✓ |
| `c_v_pvs_2_conv_ratio_hys_mon` | constant | `0x7130E` | `0x130E` | scalar | u8 le | `0.01953125*X` |  | Maximum ratio between accelerator pedal channel 2 on main controller and on monitoring unit  ✓ |
| `c_v_pvs_slop_1_mon` | constant | `0x7130F` | `0x130F` | scalar | u8 le | `0.3125*X` |  | Slope of the accelerator pedal sensor 1  ✓ |
| `c_v_pvs_slop_2_mon` | constant | `0x71310` | `0x1310` | scalar | u8 le | `0.625*X` |  | Slope of the accelerator pedal sensor 2  ✓ |
| `c_v_tps_ad_el_bol_1_mon` | constant | `0x71311` | `0x1311` | scalar | u8 le | `0.01953125*X` |  |   ✓ |
| `c_v_tps_ad_el_bol_2_mon` | constant | `0x71312` | `0x1312` | scalar | u8 le | `0.01953125*X` |  |   ✓ |
| `c_v_tps_max_mon` | constant | `0x71313` | `0x1313` | scalar | u8 le | `0.01953125*X` |  | Maximum nominal voltage of the TPS fully opened  ✓ |
| `c_v_tps_ratio_hys_mon` | constant | `0x71314` | `0x1314` | scalar | u8 le | `0.01953125*X` |  | Maximum TPS ratio error allowed  ✓ |
| `id_pvs_av_mon2__idx` | table | `0x75D5B` | `0x5D5B` | 10 | u8 le | `0.46875*X` | Y: `ldpm_tst_rec_idx_mon2` | Monitoring of pedal values  ✓ |
| `id_pvs_cru_mon2__idx` | table | `0x75D65` | `0x5D65` | 10 | u8 le | `0.46875*X` | Y: `ldpm_tst_rec_idx_mon2` |   ✓ |
| `id_pvs_grd_iga_tra__n` | table | `0x75D97` | `0x5D97` | 4 | u8 le | `11.717647*X` | Y: `ldpm_n_32_16` |   ✓ |
| `id_pvs_grd_tra_knk__n` | table | `0x75D9B` | `0x5D9B` | 4 | u8 le | `11.717647*X` | Y: `ldpm_n_32_23` |   ✓ |
| `id_tps_req_ltc_gear_at__gear` | table | `0x75F2F` | `0x5F2F` | 6 | u8 le | `1.0*X` | Y: `ldpm_gear_4` |   ✓ |
| `id_tps_req_ltc_gear_mt__gear` | table | `0x75F35` | `0x5F35` | 6 | u8 le | `1.0*X` | Y: `ldpm_gear_4` |   ✓ |
| `ip_fac_pvs_isa__pvs_cor_rpl__n` | table | `0x76ADC` | `0x6ADC` | 12 × 12 | u8 le | `0.015625*X` | X: `ldp_n_32__fac_pvs_isa`, Y: `ldp_pvs_cor_rpl__fac_pvs_isa` |   ✓ |
| `ip_fac_tps_isa__tps_av` | table | `0x76C6B` | `0x6C6B` | 6 | u8 le | `0.41662745*X` | Y: `ldp_tps_av__fac_tps_isa` |   ✓ |
| `ip_mtcpwm_vb_fac__vb` | table | `0x77C76` | `0x7C76` | 8 | u8 le | `0.0078125*X` | Y: `ldp_vb_mtcpwm_vb_fac` | Throttle position controller battery voltage correction  ✓ |
| `ip_n_max_diag__pvs_av` | table | `0x77C8F` | `0x7C8F` | 3 | u8 le | `32.0*X` | Y: `ldpm_pvs_av_3` |   ✓ |
| `ip_n_max_mtc_cur_off__pvs_av` | table | `0x77C95` | `0x7C95` | 2 | u8 le | `32.0*X` | Y: `ldp_pvs_av__n_max_mtc_cur_off` |   ✓ |
| `ip_pvs_add_fac_low_n__toil` | table | `0x77D23` | `0x7D23` | 4 | u8 le | `0.00390625*X` | Y: `ldp_toil__pvs_add_fac_low_n` |   ✓ |
| `ip_pvs_dif_cr_neg__pvs_max__n` | table | `0x77D27` | `0x7D27` | 12 × 8 | u8 le | `0.0019531373*X` | X: `ldpm_n_32_25`, Y: `ldpm_pvs_max_1` | Throttle dashpot decay factor  ✓ |
| `ip_pvs_dif_neg_fac__pvs_max__n` | table | `0x77D87` | `0x7D87` | 12 × 8 | u8 le | `0.062509802*X` | X: `ldpm_n_32_25`, Y: `ldpm_pvs_max_1` | Throttle dashpot factor  ✓ |
| `ip_pvs_fac_cs__n_dif__pvs_av` | table | `0x77DE7` | `0x7DE7` | 6 × 2 | u8 le | `0.00390625*X` | X: `ldp_pvs_av__pvs_fac_cs`, Y: `ldp_n_dif__pvs_fac_cs` |   ✓ |
| `ip_pvs_fac_cs_ssg__n_dif__pvs_av` | table | `0x77DF3` | `0x7DF3` | 6 × 2 | u8 le | `0.00390625*X` | X: `ldp_pvs_av__pvs_fac_cs_ssg`, Y: `ldp_n_dif__pvs_fac_cs_ssg` |   ✓ |
| `ip_pvs_fac_gen_at__vs_fil__n_vs` | table | `0x77DFF` | `0x7DFF` | 4 × 4 | u8 le | `0.00390625*X` | X: `ldp_n_vs__pvs_fac_gen_at`, Y: `ldp_vs_fil__pvs_fac_gen_at` |   ✓ |
| `ip_pvs_fac_gen_mt__vs_fil__n_vs` | table | `0x77E0F` | `0x7E0F` | 4 × 4 | u8 le | `0.00390625*X` | X: `ldp_n_vs__pvs_fac_gen_mt`, Y: `ldp_vs_fil__pvs_fac_gen_mt` |   ✓ |
| `ip_pvs_fac_gen_ssg__vs_fil__n_vs` | table | `0x77E1F` | `0x7E1F` | 4 × 4 | u8 le | `0.00390625*X` | X: `ldp_n_vs__pvs_fac_gen_ssg`, Y: `ldp_vs_fil__pvs_fac_gen_ssg` |   ✓ |
| `ip_pvs_fac_shift__vs_fil__pvs_av` | table | `0x77E2F` | `0x7E2F` | 4 × 4 | u8 le | `0.00390625*X` | X: `ldp_pvs_av__pvs_fac_shift`, Y: `ldp_vs_fil__pvs_fac_shift` |   ✓ |
| `ip_pvs_fac_shift_ssg__vs_fil__pv` | table | `0x77E3F` | `0x7E3F` | 4 × 4 | u8 le | `0.00390625*X` | X: `ldp_pvs_av__pvs_fac_shift_ssg`, Y: `ldp_vs_fil__pvs_fac_shift_ssg` |   ✓ |
| `ip_pvs_grd_max_neg_er__pvs_max` | table | `0x77E4F` | `0x7E4F` | 6 | u8 le | `11.717647*X` | Y: `ldpm_pvs_max_2` |   ✓ |
| `ip_pvs_grd_max_pos_er__pvs_max` | table | `0x77E55` | `0x7E55` | 6 | u8 le | `11.717647*X` | Y: `ldpm_pvs_max_2` |   ✓ |
| `ip_mtcpwm_d__tps_dif_grd` | table | `0x7B524` | `0xB524` | 8 | u16 le | `0.012207031*X-400.0` | Y: `ldp_tps_dif_grd_mtcpwm_d` | Throttle position controller D-share  ✓ |
| `ip_mtcpwm_i__tps_dif` | table | `0x7B534` | `0xB534` | 8 | u16 le | `0.0030517578*X-100.0` | Y: `ldp_tps_dif_mtcpwm_i` | Throttle position controller I-share  ✓ |
| `ip_mtcpwm_p__tps_dif` | table | `0x7B544` | `0xB544` | 8 | u16 le | `0.012207031*X-400.0` | Y: `ldp_tps_dif_mtcpwm_p` | Throttle position controller P-share  ✓ |
| `ip_pvs_cor_max_rpl_0__npvscor` | table | `0x7B6C6` | `0xB6C6` | 6 × 6 | u16 le | `0.0018310547*X` | X: `ldpm_pvs_cor_3`, Y: `ldpm_n_23` | Minimum pedal input for activation of pedal input correction - Neutral  ✓ |
| `ip_pvs_cor_max_rpl_1__npvscor` | table | `0x7B70E` | `0xB70E` | 6 × 6 | u16 le | `0.0018310547*X` | X: `ldpm_pvs_cor_3`, Y: `ldpm_n_23` | Minimum pedal input for activation of pedal input correction - First gear  ✓ |
| `ip_pvs_cor_max_rpl_2__npvscor` | table | `0x7B756` | `0xB756` | 6 × 6 | u16 le | `0.0018310547*X` | X: `ldpm_pvs_cor_3`, Y: `ldpm_n_23` | Minimum pedal input for activation of pedal input correction -  Second gear  ✓ |
| `ip_pvs_cor_max_rpl_3__npvscor` | table | `0x7B79E` | `0xB79E` | 6 × 6 | u16 le | `0.0018310547*X` | X: `ldpm_pvs_cor_3`, Y: `ldpm_n_23` | Minimum pedal input for activation of pedal input correction -  Third gear  ✓ |
| `ip_pvs_cor_max_rpl_4__npvscor` | table | `0x7B7E6` | `0xB7E6` | 6 × 6 | u16 le | `0.0018310547*X` | X: `ldpm_pvs_cor_3`, Y: `ldpm_n_23` | Minimum pedal input for activation of pedal input correction - Fourth gear  ✓ |
| `ip_pvs_cor_max_rpl_5__npvscor` | table | `0x7B82E` | `0xB82E` | 6 × 6 | u16 le | `0.0018310547*X` | X: `ldpm_pvs_cor_3`, Y: `ldpm_n_23` | Minimum pedal input for activation of pedal input correction - Fifth gear  ✓ |
| `ip_pvs_cor_rpl_lgrd_0__npvscor` | table | `0x7B876` | `0xB876` | 6 × 6 | u16 le | `0.0018310547*X` | X: `ldpm_pvs_cor_2`, Y: `ldpm_n_18` | Change limitation gradient for pedal input correction - Neutral  ✓ |
| `ip_pvs_cor_rpl_lgrd_1__npvscor` | table | `0x7B8BE` | `0xB8BE` | 6 × 6 | u16 le | `0.0018310547*X` | X: `ldpm_pvs_cor_2`, Y: `ldpm_n_18` | Change limitation gradient for pedal input correction - First gear  ✓ |
| `ip_pvs_cor_rpl_lgrd_2__npvscor` | table | `0x7B906` | `0xB906` | 6 × 6 | u16 le | `0.0018310547*X` | X: `ldpm_pvs_cor_2`, Y: `ldpm_n_18` | Change limitation gradient for pedal input correction - Second gear  ✓ |
| `ip_pvs_cor_rpl_lgrd_3__npvscor` | table | `0x7B94E` | `0xB94E` | 6 × 6 | u16 le | `0.0018310547*X` | X: `ldpm_pvs_cor_2`, Y: `ldpm_n_18` | Change limitation gradient for pedal input correction - Third gear  ✓ |
| `ip_pvs_cor_rpl_lgrd_4__npvscor` | table | `0x7B996` | `0xB996` | 6 × 6 | u16 le | `0.0018310547*X` | X: `ldpm_pvs_cor_2`, Y: `ldpm_n_18` | Change limitation gradient for pedal input correction - Fourth gear  ✓ |
| `ip_pvs_cor_rpl_lgrd_5__npvscor` | table | `0x7B9DE` | `0xB9DE` | 6 × 6 | u16 le | `0.0018310547*X` | X: `ldpm_pvs_cor_2`, Y: `ldpm_n_18` | Change limitation gradient for pedal input correction - Fifth gear  ✓ |
| `ip_pvs_isa_isapwm__isapwm` | table | `0x7BA30` | `0xBA30` | 12 | u16 le | `0.0018252094*X` | Y: `ldp_isapwm__pvs_isa_isapwm` | Idle valve duty cycle to pedal input translation table  ✓ |
| `ip_pvs_lgrd_asr__pvs_driv` | table | `0x7BA48` | `0xBA48` | 4 | u16 le | `0.0018310552*X` | Y: `ldp_pvs_driv__pvs_lgrd_asr` |   ✓ |
| `ip_pvs_ratio_hys__v_pvs_min` | table | `0x7BA62` | `0xBA62` | 6 | u16 le | `0.0048828125*X` | Y: `ldp_v_pvs_min__pvs_ratio_hys` |   ✓ |
| `ip_t_pvs_cor_rpl_0__npvscor` | table | `0x7C4F0` | `0xC4F0` | 6 × 6 | u16 le | `0.01*X` | X: `ldpm_pvs_cor_1`, Y: `ldpm_n_16` | Duration of pedal input correction - Neutral  ✓ |
| `ip_t_pvs_cor_rpl_1__npvscor` | table | `0x7C538` | `0xC538` | 6 × 6 | u16 le | `0.01*X` | X: `ldpm_pvs_cor_1`, Y: `ldpm_n_16` | Duration of pedal input correction - First gear  ✓ |
| `ip_t_pvs_cor_rpl_2__npvscor` | table | `0x7C580` | `0xC580` | 6 × 6 | u16 le | `0.01*X` | X: `ldpm_pvs_cor_1`, Y: `ldpm_n_16` | Duration of pedal input correction - Second gear  ✓ |
| `ip_t_pvs_cor_rpl_3__npvscor` | table | `0x7C5C8` | `0xC5C8` | 6 × 6 | u16 le | `0.01*X` | X: `ldpm_pvs_cor_1`, Y: `ldpm_n_16` | Duration of pedal input correction - Third gear  ✓ |
| `ip_t_pvs_cor_rpl_4__npvscor` | table | `0x7C610` | `0xC610` | 6 × 6 | u16 le | `0.01*X` | X: `ldpm_pvs_cor_1`, Y: `ldpm_n_16` | Duration of pedal input correction - Fourth gear  ✓ |
| `ip_t_pvs_cor_rpl_5__npvscor` | table | `0x7C658` | `0xC658` | 6 × 6 | u16 le | `0.01*X` | X: `ldpm_pvs_cor_1`, Y: `ldpm_n_16` | Duration of pedal input correction - Fifth gear  ✓ |
| `ip_t_tps_req_ltc_max_0__n__maf_m` | table | `0x7C7D4` | `0xC7D4` | 6 × 4 | u16 le | `0.01*X` | X: `ldpm_maf_mmv_2`, Y: `ldpm_n_25` |   ✓ |
| `ip_t_tps_req_ltc_max_1__n__maf_m` | table | `0x7C804` | `0xC804` | 6 × 4 | u16 le | `0.01*X` | X: `ldpm_maf_mmv_2`, Y: `ldpm_n_25` |   ✓ |
| `ip_t_tps_req_ltc_max_2__n__maf_m` | table | `0x7C834` | `0xC834` | 6 × 4 | u16 le | `0.01*X` | X: `ldpm_maf_mmv_2`, Y: `ldpm_n_25` |   ✓ |
| `ip_t_tps_req_ltc_max_3__n__maf_m` | table | `0x7C864` | `0xC864` | 6 × 4 | u16 le | `0.01*X` | X: `ldpm_maf_mmv_2`, Y: `ldpm_n_25` |   ✓ |
| `ip_t_tps_req_ltc_max_4__n__maf_m` | table | `0x7C894` | `0xC894` | 6 × 4 | u16 le | `0.01*X` | X: `ldpm_maf_mmv_2`, Y: `ldpm_n_25` |   ✓ |
| `ip_t_tps_req_ltc_max_5__n__maf_m` | table | `0x7C8C4` | `0xC8C4` | 6 × 4 | u16 le | `0.01*X` | X: `ldpm_maf_mmv_2`, Y: `ldpm_n_25` |   ✓ |
| `ip_tps_max_tps_ratio_diag__n` | table | `0x7E264` | `0xE264` | 4 | u16 le | `0.0072941464*X` | Y: `ldp_n__tps_max_tps_ratio_diag` |   ✓ |
| `ip_tps_req_ltc_lgrd_0__n__maf_mm` | table | `0x7E26C` | `0xE26C` | 6 × 4 | u16 le | `0.0072941464*X` | X: `ldpm_maf_mmv_3`, Y: `ldpm_n_26` |   ✓ |
| `ip_tps_req_ltc_lgrd_1__n__maf_mm` | table | `0x7E29C` | `0xE29C` | 6 × 4 | u16 le | `0.0072941464*X` | X: `ldpm_maf_mmv_3`, Y: `ldpm_n_26` |   ✓ |
| `ip_tps_req_ltc_lgrd_2__n__maf_mm` | table | `0x7E2CC` | `0xE2CC` | 6 × 4 | u16 le | `0.0072941464*X` | X: `ldpm_maf_mmv_3`, Y: `ldpm_n_26` |   ✓ |
| `ip_tps_req_ltc_lgrd_3__n__maf_mm` | table | `0x7E2FC` | `0xE2FC` | 6 × 4 | u16 le | `0.0072941464*X` | X: `ldpm_maf_mmv_3`, Y: `ldpm_n_26` |   ✓ |
| `ip_tps_req_ltc_lgrd_4__n__maf_mm` | table | `0x7E32C` | `0xE32C` | 6 × 4 | u16 le | `0.0072941464*X` | X: `ldpm_maf_mmv_3`, Y: `ldpm_n_26` |   ✓ |
| `ip_tps_req_ltc_lgrd_5__n__maf_mm` | table | `0x7E35C` | `0xE35C` | 6 × 4 | u16 le | `0.0072941464*X` | X: `ldpm_maf_mmv_3`, Y: `ldpm_n_26` |   ✓ |
| `ip_tps_req_ltc_min_0__n__maf_mmv` | table | `0x7E38C` | `0xE38C` | 6 × 4 | u16 le | `0.0072941464*X` | X: `ldpm_maf_mmv_1`, Y: `ldpm_n_24` |   ✓ |
| `ip_tps_req_ltc_min_1__n__maf_mmv` | table | `0x7E3BC` | `0xE3BC` | 6 × 4 | u16 le | `0.0072941464*X` | X: `ldpm_maf_mmv_1`, Y: `ldpm_n_24` |   ✓ |
| `ip_tps_req_ltc_min_2__n__maf_mmv` | table | `0x7E3EC` | `0xE3EC` | 6 × 4 | u16 le | `0.0072941464*X` | X: `ldpm_maf_mmv_1`, Y: `ldpm_n_24` |   ✓ |
| `ip_tps_req_ltc_min_3__n__maf_mmv` | table | `0x7E41C` | `0xE41C` | 6 × 4 | u16 le | `0.0072941464*X` | X: `ldpm_maf_mmv_1`, Y: `ldpm_n_24` |   ✓ |
| `ip_tps_req_ltc_min_4__n__maf_mmv` | table | `0x7E44C` | `0xE44C` | 6 × 4 | u16 le | `0.0072941464*X` | X: `ldpm_maf_mmv_1`, Y: `ldpm_n_24` |   ✓ |
| `ip_tps_req_ltc_min_5__n__maf_mmv` | table | `0x7E47C` | `0xE47C` | 6 × 4 | u16 le | `0.0072941464*X` | X: `ldpm_maf_mmv_1`, Y: `ldpm_n_24` |   ✓ |
| `ip_tps_sp_amp_cor_st__fac_amp__n` | table | `0x7E4AC` | `0xE4AC` | 6 × 4 | u16 le | `0.0018310547*X-60.0` | X: `ldpm_n_22`, Y: `ldp_fac_amp__tps_sp_amp_cor_st` |   ✓ |
| `ip_tps_sp_pvs__pvs__n` | table | `0x7E4DC` | `0xE4DC` | 12 × 12 | u16 le | `0.0018310547*X` | X: `ldpm_n_32_3`, Y: `ldpm_pvs_3` | Throttle position setpoint based on accelerator pedal input  ✓ |
| `ip_tps_sp_pvs_add_low_n__n_dif__` | table | `0x7E5FC` | `0xE5FC` | 4 × 4 | u16 le | `0.0018310547*X` | X: `ldpm_n_grd_1`, Y: `ldpm_n_dif_1` |   ✓ |
| `ip_tps_sp_st__tco__n` | table | `0x7E61C` | `0xE61C` | 8 × 4 | u16 le | `0.0018310547*X` | X: `ldpm_n_22`, Y: `ldpm_tco_3` | Throttle position setpoint at engine start  ✓ |
| `ip_tps_sp_st_pvs__pvs_av` | table | `0x7E65C` | `0xE65C` | 4 | u16 le | `0.0018310547*X` | Y: `ldp_pvs_av__tps_sp_st_pvs` | Throttle position setpoint based on accelerator pedal input during engine start  ✓ |
| `ip_fac_tps_isa_mon` | table | `0x7EC6C` | `0xEC6C` | 6 | u8 le | `0.41662745*X` | Y: `ldp_tps_av_mon__fac_tps_isa_mon` |   ✓ |
| `ip_pvs_ratio_hys_mon` | table | `0x7ED34` | `0xED34` | 6 | u8 le | `0.390625*X` | Y: `ldp_pv_av_min__pvs_ratio_hys_mon` | Maximum accelerator pedal ratio error allowed  ✓ |
