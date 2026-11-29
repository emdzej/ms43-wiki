# Idle Speed

158 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `t_isapwm_erg_as` | constant | `0x7009B` | `0x009B` | scalar | s8 le | `0.39062745*X+0.00031372549` |  | Idle actuator duty cycle offset  ✓ |
| `c_crlc_isapwm_diagcps` | constant | `0x700F4` | `0x00F4` | scalar | u16 le | `0.000015258789*X` |  |   ✓ |
| `c_crlc_isapwm_n_dif` | constant | `0x700F6` | `0x00F6` | scalar | u16 le | `0.000015258789*X` |  |   ✓ |
| `c_isapwm_accin_dec_tra` | constant | `0x706C8` | `0x06C8` | scalar | u16 le | `0.0061137671*X-0.0059137671` |  | ISAPWM_TRA_ACCIN reset change limitation  ✓ |
| `c_isapwm_accin_max_ad_is` | constant | `0x706CA` | `0x06CA` | scalar | u16 le | `0.0015258797*X` |  | Maximum adaptive value with air condition compressor  ✓ |
| `c_isapwm_acin_lgrd_is` | constant | `0x706CC` | `0x06CC` | scalar | u16 le | `0.0061034929*X-0.0000034929165` |  |   ✓ |
| `c_isapwm_ad_max_is` | constant | `0x706CE` | `0x06CE` | scalar | u16 le | `0.0015258797*X` |  | Maximum adaptive value without air condition compressor  ✓ |
| `c_isapwm_add_i` | constant | `0x706D0` | `0x06D0` | scalar | u16 le | `0.0015258789*X` |  | Integral component correction in case of rapid engine speed drop  ✓ |
| `c_isapwm_dyw_is` | constant | `0x706D2` | `0x06D2` | scalar | u16 le | `0.0015258789*X` |  |   ✓ |
| `c_isapwm_isa_diag` | constant | `0x706D4` | `0x06D4` | scalar | u16 le | `0.0015258789*X` |  |   ✓ |
| `c_isapwm_lgrd_crp` | constant | `0x706D6` | `0x06D6` | scalar | u16 le | `0.0061034929*X-0.0000034929165` |  |   ✓ |
| `c_isapwm_lgrd_ecf` | constant | `0x706D8` | `0x06D8` | scalar | u16 le | `0.0061034929*X-0.0000034929165` |  |   ✓ |
| `c_isapwm_lgrd_hpa` | constant | `0x706DA` | `0x06DA` | scalar | u16 le | `0.0061034929*X-0.0000034929165` |  |   ✓ |
| `c_isapwm_ltg` | constant | `0x706DC` | `0x06DC` | scalar | u16 le | `0.0061035142*X` |  |   ✓ |
| `c_isapwm_maf_min_isa_diag` | constant | `0x706DE` | `0x06DE` | scalar | u16 le | `0.0015258789*X` |  |   ✓ |
| `c_isapwm_off_high` | constant | `0x706E0` | `0x06E0` | scalar | u16 le | `0.0015258789*X` |  |   ✓ |
| `c_isapwm_off_low` | constant | `0x706E2` | `0x06E2` | scalar | u16 le | `0.0015258789*X` |  |   ✓ |
| `c_isapwm_pste_add_max` | constant | `0x706E4` | `0x06E4` | scalar | u16 le | `0.0061035142*X` |  |   ✓ |
| `c_isapwm_sap_dec_tra` | constant | `0x706E6` | `0x06E6` | scalar | u16 le | `0.0061137671*X-0.0059137671` |  |   ✓ |
| `c_isapwm_slow_pu_dec` | constant | `0x706E8` | `0x06E8` | scalar | u16 le | `0.0061034929*X-0.0000034929165` |  |   ✓ |
| `c_lgrd_isapwm_off` | constant | `0x70722` | `0x0722` | scalar | u16 le | `0.0015258789*X` |  |   ✓ |
| `c_n_isapwm_add_on` | constant | `0x707A6` | `0x07A6` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_n_sp_is_ivvt_diag` | constant | `0x707BA` | `0x07BA` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_t_max_is` | constant | `0x708D4` | `0x08D4` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  | Time delay to detect vehicle running  ✓ |
| `c_t_min_d_isa` | constant | `0x708E8` | `0x08E8` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  | Time delay to abort D - component idle-control device with LV_INF function  ✓ |
| `c_t_min_ris` | constant | `0x708EC` | `0x08EC` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  | Engine speed variation check period if N_DIF_COR &lt; 0  ✓ |
| `c_t_tot_isa_ctl_low_n` | constant | `0x70916` | `0x0916` | scalar | u16 le | `0.01*X+0.01` |  |   ✓ |
| `c_crlc_ad_is` | constant | `0x70B2D` | `0x0B2D` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_crlc_isa_diag` | constant | `0x70B32` | `0x0B32` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_cycnr_isa_off` | constant | `0x70B43` | `0x0B43` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_dyw_cycnr_is` | constant | `0x70B48` | `0x0B48` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_fac_ch_2_n_sp_red` | constant | `0x70B54` | `0x0B54` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_fac_isapwm_accin_ad` | constant | `0x70B6E` | `0x0B6E` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_isapwm_accin_lgrd` | constant | `0x70BA8` | `0x0BA8` | scalar | u8 le | `0.0061015354*X+0.00050846457` |  | IP_ISAPWM_ACCIN change limitation  ✓ |
| `c_isapwm_ad_max_isa` | constant | `0x70BA9` | `0x0BA9` | scalar | u8 le | `0.390625*X` |  | Maximum ISAPWM for idle-charge actuator characteristic adaptation  ✓ |
| `c_isapwm_ad_min_isa` | constant | `0x70BAA` | `0x0BAA` | scalar | u8 le | `0.390625*X` |  | Minimum ISAPWM for idle-charge actuator characteristic adaptation  ✓ |
| `c_isapwm_crlc_is` | constant | `0x70BAB` | `0x0BAB` | scalar | u8 le | `0.00390625*X` |  | Filtering factor for ISAPWM_MMV_IS  ✓ |
| `c_isapwm_d_lgrd` | constant | `0x70BAC` | `0x0BAC` | scalar | u8 le | `0.097654904*X` |  | Derivative component change limitation  ✓ |
| `c_isapwm_dyw_diagcps` | constant | `0x70BAD` | `0x0BAD` | scalar | u8 le | `0.390625*X` |  |   ✓ |
| `c_isapwm_dyw_n_dif` | constant | `0x70BAE` | `0x0BAE` | scalar | u8 le | `0.390625*X` |  |   ✓ |
| `c_isapwm_lgrd` | constant | `0x70BAF` | `0x0BAF` | scalar | u8 le | `0.097654726*X+0.000045273898` |  | Idle controller change limitation  ✓ |
| `c_maf_max_is_diag` | constant | `0x70BCF` | `0x0BCF` | scalar | u8 le | `5.4470588*X` |  |   ✓ |
| `c_n_isa_diag` | constant | `0x70BEC` | `0x0BEC` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_max_n_isa` | constant | `0x70C09` | `0x0C09` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_sp_add_max_sif` | constant | `0x70C20` | `0x0C20` | scalar | u8 le | `2.0*X-256.0` |  |   ✓ |
| `c_n_sp_add_min_sif` | constant | `0x70C21` | `0x0C21` | scalar | u8 le | `2.0*X-256.0` |  |   ✓ |
| `c_n_sp_lgrd_ch_2_red` | constant | `0x70C24` | `0x0C24` | scalar | u8 le | `0.03125*X` |  |   ✓ |
| `c_n_sp_lgrd_is` | constant | `0x70C25` | `0x0C25` | scalar | u8 le | `0.25*X` |  | Nominal idle speed change limitation  ✓ |
| `c_pq_turb_sys_isa_diag` | constant | `0x70C3C` | `0x0C3C` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_sum_n_dif_max` | constant | `0x70C65` | `0x0C65` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_sum_n_dif_max_diag` | constant | `0x70C66` | `0x0C66` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_t_cycnr_is` | constant | `0x70C83` | `0x0C83` | scalar | u8 le | `0.1*X000` |  |   ✓ |
| `c_t_cycnr_is_plaus` | constant | `0x70C84` | `0x0C84` | scalar | u8 le | `0.1*X+1.3877788e-017` |  |   ✓ |
| `c_t_is_ch_2_n_sp_red` | constant | `0x70C99` | `0x0C99` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_t_isapwm_off` | constant | `0x70C9C` | `0x0C9C` | scalar | u8 le | `10.0*X` |  |   ✓ |
| `c_tco_accin_ad_min_is` | constant | `0x70CD4` | `0x0CD4` | scalar | u8 le | `0.75*X-48.0` |  | Minimum coolant temperature for idle adaptation with air condition compressor  ✓ |
| `c_tco_ad_max_is` | constant | `0x70CD5` | `0x0CD5` | scalar | u8 le | `0.75*X-48.0` |  | Maximum coolant temperature for idle adaptation  ✓ |
| `c_tco_ad_min_is` | constant | `0x70CD6` | `0x0CD6` | scalar | u8 le | `0.75*X-48.0` |  | Minimum coolant temperature for idle adaptation without air condition compressor  ✓ |
| `c_tco_min_n_sp_add_sif` | constant | `0x70D05` | `0x0D05` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tco_n_sp_add_heat` | constant | `0x70D0F` | `0x0D0F` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tco_n_sp_add_heat_hys` | constant | `0x70D10` | `0x0D10` | scalar | u8 le | `0.75*X` |  |   ✓ |
| `c_tia_n_sp_add_heat` | constant | `0x70D49` | `0x0D49` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tia_n_sp_add_heat_hys` | constant | `0x70D4A` | `0x0D4A` | scalar | u8 le | `0.75*X` |  |   ✓ |
| `c_n_grd_isapwm_i_add` | constant | `0x70E2D` | `0x0E2D` | scalar | s8 le | `32.0*X` |  | Minimum engine speed gradient to have rapid engine speed drop  ✓ |
| `c_n_grd_min` | constant | `0x70E2F` | `0x0E2F` | scalar | s8 le | `32.0*X` |  | Negative engine speed gradient threshold when isapwm_d_is is inactive  ✓ |
| `c_n_grd_min_d` | constant | `0x70E30` | `0x0E30` | scalar | s8 le | `32.0*X` |  | Negative engine speed gradient threshold when isapwm_d_is is active  ✓ |
| `c_tam_n_sp_add_heat` | constant | `0x70E3B` | `0x0E3B` | scalar | s8 le | `1.0*X` |  |   ✓ |
| `c_isapwm_accin_i_max` | constant | `0x70E48` | `0x0E48` | scalar | s16 le | `0.0015258793*X+0.000012939651` |  | Maximum integral component out of idle with air condition compressor active  ✓ |
| `c_isapwm_accin_i_min` | constant | `0x70E4A` | `0x0E4A` | scalar | s16 le | `0.0015258793*X+0.000012939651` |  | Minimum integral component out of idle with air condition compressor active  ✓ |
| `c_isapwm_accin_min_ad_is` | constant | `0x70E4C` | `0x0E4C` | scalar | s16 le | `0.0015258789*X` |  | Minimum adaptive value with air condition compressor  ✓ |
| `c_isapwm_accin_vs_i_max_is` | constant | `0x70E4E` | `0x0E4E` | scalar | s16 le | `0.0015258793*X+0.000012939651` |  | Maximum integral component in idle with vehicle running with air condition compressor  ✓ |
| `c_isapwm_accin_vs_i_min_is` | constant | `0x70E50` | `0x0E50` | scalar | s16 le | `0.0015258793*X+0.000012939651` |  | Minimum integral component in idle with vehicle running with air condition compressor  ✓ |
| `c_isapwm_amt_add_max` | constant | `0x70E52` | `0x0E52` | scalar | s16 le | `0.0061035142*X-0.000048242924` |  |   ✓ |
| `c_isapwm_i_max` | constant | `0x70E54` | `0x0E54` | scalar | s16 le | `0.0015258793*X+0.000012939651` |  | Maximum integral component in idle and vehicle stopped  ✓ |
| `c_isapwm_i_max_is` | constant | `0x70E56` | `0x0E56` | scalar | s16 le | `0.0015258793*X+0.000012939651` |  | Maximum integral component in idle and vehicle running  ✓ |
| `c_isapwm_i_min` | constant | `0x70E58` | `0x0E58` | scalar | s16 le | `0.0015258793*X+0.000012939651` |  | Minimum integral component in idle and vehicle stopped  ✓ |
| `c_isapwm_i_min_is` | constant | `0x70E5A` | `0x0E5A` | scalar | s16 le | `0.0015258793*X+0.000012939651` |  | Minimum integral component in idle and vehicle running  ✓ |
| `c_isapwm_min_ad_is` | constant | `0x70E5C` | `0x0E5C` | scalar | s16 le | `0.0015258789*X` |  |   ✓ |
| `c_isapwm_vs_i_max_is` | constant | `0x70E5E` | `0x0E5E` | scalar | s16 le | `0.0015258793*X+0.000012939651` |  | Maximum integral component in idle with vehicle running without air condition compressor  ✓ |
| `c_isapwm_vs_i_min_is` | constant | `0x70E60` | `0x0E60` | scalar | s16 le | `0.0015258793*X+0.000012939651` |  | Minimum integral component in idle with vehicle running without air condition compressor  ✓ |
| `ip_fac_isapwm_n_sp_add_sif__tco` | table | `0x768A6` | `0x68A6` | 6 | u8 le | `0.00390625*X` | Y: `ldpm_tco_4` |   ✓ |
| `ip_fac_isapwm_vb__vb` | table | `0x768AC` | `0x68AC` | 8 | u8 le | `0.0078125*X` | Y: `ldpm_vb_1` |   ✓ |
| `ip_fac_n_sp_add_sif__tco` | table | `0x76A92` | `0x6A92` | 6 | u8 le | `0.00390625*X` | Y: `ldpm_tco_4` |   ✓ |
| `ip_fac_pq_isa__isapwm` | table | `0x76AD8` | `0x6AD8` | 4 | u8 le | `0.0078125*X` | Y: `ldp_isapwm__fac_pq_isa` |   ✓ |
| `ip_fac_turb__isapwm__pq_turb_sys` | table | `0x76C81` | `0x6C81` | 6 × 6 | u8 le | `0.00390625*X` | X: `ldp_pq_turb_sys__fac_turb`, Y: `ldp_isapwm__fac_turb` |   ✓ |
| `ip_isapwm_d_is__n_grd` | table | `0x7783E` | `0x783E` | 4 | u8 le | `0.3906251*X-50.0` | Y: `ldp_n_grd__isapwm_d_is` | D component of idle controller  ✓ |
| `ip_isapwm_n_sp_add_spi__n_dif_si` | table | `0x77842` | `0x7842` | 6 | u8 le | `0.1953125*X-25.0` | Y: `ldp_n_dif_spi__isapwm_n_sp_add_s` |   ✓ |
| `ip_isapwm_p_is__n_dif_cor` | table | `0x77848` | `0x7848` | 12 | u8 le | `0.3906251*X-50.0` | Y: `ldp_n_dif_cor__isapwm_p_is` | P component of idle controller  ✓ |
| `ip_isapwm_tco_fac_is__tco` | table | `0x77854` | `0x7854` | 4 | u8 le | `0.0078125*X` | Y: `ldpm_tco_8` | Idle controller temperature weighting  ✓ |
| `ip_n_sp_lgrd_ch_2__tco` | table | `0x77CB3` | `0x7CB3` | 8 | u8 le | `0.03125*X` | Y: `ldp_tco__n_sp_lgrd_ch_2` |   ✓ |
| `id_dri_n_sp_min_vb__vb_mmv` | table | `0x79206` | `0x9206` | 2 | u16 le | `0.25*X` | Y: `ldpm_vb_mmv_1` |   ✓ |
| `id_isapwm_slow_pu__n` | table | `0x7923A` | `0x923A` | 6 | u16 le | `0.0061035142*X` | Y: `ldpm_n_32_45` |   ✓ |
| `id_n_sp_min_vb__vb_mmv` | table | `0x79276` | `0x9276` | 2 | u16 le | `0.25*X` | Y: `ldpm_vb_mmv_1` |   ✓ |
| `ip_acin_n_sp_add_ccb__cha_cdn_ba` | table | `0x79546` | `0x9546` | 6 | u16 le | `0.03125*X` | Y: `ldpm_cha_cdn_bat_1` |   ✓ |
| `ip_acin_n_sp_add_heat__tco` | table | `0x79552` | `0x9552` | 6 | u16 le | `0.25*X` | Y: `ldpm_tco_4` |   ✓ |
| `ip_acin_n_sp_is__tco` | table | `0x7955E` | `0x955E` | 6 | u16 le | `0.25*X` | Y: `ldpm_tco_4` | Nominal idle speed with air conditioner switched on  ✓ |
| `ip_dri_acin_n_sp_add_ccb__cha_cd` | table | `0x79EF8` | `0x9EF8` | 6 | u16 le | `0.03125*X` | Y: `ldpm_cha_cdn_bat_1` |   ✓ |
| `ip_dri_acin_n_sp_add_heat__tco` | table | `0x79F04` | `0x9F04` | 6 | u16 le | `0.25*X` | Y: `ldpm_tco_4` |   ✓ |
| `ip_dri_acin_n_sp_is__tco` | table | `0x79F10` | `0x9F10` | 6 | u16 le | `0.25*X` | Y: `ldpm_tco_4` | Nominal idle speed with DRIVE (A/T) engaged and air conditioner switched on  ✓ |
| `ip_dri_n_sp_add_ch_2__tco_st__km` | table | `0x79F1C` | `0x9F1C` | 8 × 4 | u16 le | `0.03125*X` | X: `ldpm_km_ctr_1`, Y: `ldpm_tco_st_3` |   ✓ |
| `ip_dri_n_sp_add_cha_cdn_bat__cha` | table | `0x79F5C` | `0x9F5C` | 6 | u16 le | `0.03125*X` | Y: `ldpm_cha_cdn_bat_1` | Nominal idle speed offset with catalyst heating function active and LV_DRI = 1  ✓ |
| `ip_dri_n_sp_add_heat__tco` | table | `0x79F68` | `0x9F68` | 6 | u16 le | `0.25*X` | Y: `ldpm_tco_4` |   ✓ |
| `ip_dri_n_sp_is__tco` | table | `0x79F74` | `0x9F74` | 6 | u16 le | `0.25*X` | Y: `ldpm_tco_4` | Nominal idle speed with DRIVE (A/T) engaged  ✓ |
| `ip_fac_isapwm_accin_cor__pvs_cor` | table | `0x7A100` | `0xA100` | 4 × 4 | u16 le | `0.000015258789*X` | X: `ldp_n__fac_isapwm_accin_cor`, Y: `ldp_pvs_cor_rpl__fac_isapwm_acci` |   ✓ |
| `ip_fac_isapwm_cor__pvs_cor_rpl__` | table | `0x7A120` | `0xA120` | 8 × 4 | u16 le | `0.000015258789*X` | X: `ldp_n__fac_isapwm_cor`, Y: `ldp_pvs_cor_rpl__fac_isapwm_cor` |   ✓ |
| `ip_fac_isapwm_load_cor` | table | `0x7A160` | `0xA160` | 4 × 4 | u16 le | `0.00024414063*X` | X: `ldp_isapwm_load__fac_isapwm_cor`, Y: `ldp_n__fac_isapwm_load_cor` |   ✓ |
| `ip_isapwm__tco` | table | `0x7A2E0` | `0xA2E0` | 6 | u16 le | `0.0061035142*X` | Y: `ldpm_tco_4` |   ✓ |
| `ip_isapwm_accin__tq_acc__tam` | table | `0x7A2EC` | `0xA2EC` | 4 × 4 | u16 le | `0.0061035142*X` | X: `ldp_tam__isapwm_accin`, Y: `ldpm_tq_accin_can_1` | Idle - charge actuator opening corr. with A/C compressor versus intake air temperature and A/C pressure level  ✓ |
| `ip_isapwm_accin_n_maf__n__pq` | table | `0x7A30C` | `0xA30C` | 4 × 6 | u16 le | `0.00024414063*X` | X: `ldpm_pq_turb_sys_1`, Y: `ldpm_n_9` | Idle - charge actuator opening correction with air condition compressor versus operating point  ✓ |
| `ip_isapwm_accin_tra__n__tq_acc` | table | `0x7A33C` | `0xA33C` | 4 × 4 | u16 le | `0.0061035142*X-200.0` | X: `ldpm_tq_accin_can_1`, Y: `ldpm_n_9` | ISAPWM_TRA_ACCIN set value when air condition compressor is enabled out of idle  ✓ |
| `ip_isapwm_acin__tco` | table | `0x7A35C` | `0xA35C` | 6 | u16 le | `0.0061035142*X` | Y: `ldpm_tco_4` |   ✓ |
| `ip_isapwm_add_at__tqconvcan__pvs` | table | `0x7A368` | `0xA368` | 6 × 6 | u16 le | `0.0061035142*X` | X: `ldp_pvs_av__isapwm_add_at`, Y: `ldp_tq_conv_can__isapwm_add_at` |   ✓ |
| `ip_isapwm_add_pste__ang_pste__to` | table | `0x7A3B0` | `0xA3B0` | 6 × 4 | u16 le | `0.0061035142*X` | X: `ldp_toil__isapwm_add_pste`, Y: `ldp_ang_pste__isapwm_add_pste` |   ✓ |
| `ip_isapwm_add_tq_conv__tqconvcan` | table | `0x7A3E0` | `0xA3E0` | 6 × 6 | u16 le | `0.0061035142*X` | X: `ldp_pvs_av__isapwm_add_tq_conv`, Y: `ldp_tq_conv_can__isapwm_add_tqco` |   ✓ |
| `ip_isapwm_amt__tco` | table | `0x7A428` | `0xA428` | 6 | u16 le | `0.0061035142*X` | Y: `ldpm_tco_4` |   ✓ |
| `ip_isapwm_ast__tco` | table | `0x7A434` | `0xA434` | 6 | u16 le | `0.0061035142*X` | Y: `ldpm_tco_25` |   ✓ |
| `ip_isapwm_ast_lgrd_dec__tco` | table | `0x7A440` | `0xA440` | 6 | u16 le | `0.0061034929*X-0.0000034929165` | Y: `ldpm_tco_25` |   ✓ |
| `ip_isapwm_at__tco` | table | `0x7A44C` | `0xA44C` | 6 | u16 le | `0.0061035142*X` | Y: `ldpm_tco_4` |   ✓ |
| `ip_isapwm_ch_2_n__tco__n_dif_ch_` | table | `0x7A458` | `0xA458` | 8 × 6 | u16 le | `0.0061035142*X` | X: `ldpm_n_dif_ch_2_1`, Y: `ldpm_tco_13` |   ✓ |
| `ip_isapwm_ch_dec__tco` | table | `0x7A4B8` | `0xA4B8` | 8 | u16 le | `0.0061034929*X-0.0000034929165` | Y: `ldpm_tco_13` |   ✓ |
| `ip_isapwm_ch_iga__tco__igadifch` | table | `0x7A4C8` | `0xA4C8` | 8 × 6 | u16 le | `0.0061035142*X` | X: `ldp_iga_dif_ch_1__isapwm_ch_iga`, Y: `ldpm_tco_13` |   ✓ |
| `ip_isapwm_cha_cdn_bat__n_sp_dif_` | table | `0x7A528` | `0xA528` | 4 | u16 le | `0.0061035142*X` | Y: `ldp_n_sp_dif_bat__isapwm_cha_cdn` |   ✓ |
| `ip_isapwm_cor_isa__isapwm_tps` | table | `0x7A530` | `0xA530` | 8 | u16 le | `0.0015258789*X` | Y: `ldp_isapwm_tps__isapwm_cor_isa` | Idle charge actuator characteristic linearization  ✓ |
| `ip_isapwm_dri__tco` | table | `0x7A540` | `0xA540` | 6 | u16 le | `0.0061035142*X` | Y: `ldpm_tco_4` | Basic idle - charge opening with A/T in DRIVE or REVERSE  ✓ |
| `ip_isapwm_dri_acin__tco` | table | `0x7A54C` | `0xA54C` | 6 | u16 le | `0.0061035142*X` | Y: `ldpm_tco_4` | Basic idle - charge opening with A/T in DRIVE or REVERSE and air condition is selected  ✓ |
| `ip_isapwm_dri_ch_2_n__tco__n_dif` | table | `0x7A558` | `0xA558` | 8 × 6 | u16 le | `0.0061035142*X` | X: `ldpm_n_dif_ch_2_1`, Y: `ldpm_tco_13` |   ✓ |
| `ip_isapwm_dri_cha_cdn_bat__n_sp_` | table | `0x7A5B8` | `0xA5B8` | 4 | u16 le | `0.0061035142*X` | Y: `ldp_n_sp_dif_bat__isapwm_dri_cha` |   ✓ |
| `ip_isapwm_dri_lgrd_dec__tco` | table | `0x7A5C0` | `0xA5C0` | 6 | u16 le | `0.0061034929*X-0.0000034929165` | Y: `ldpm_tco_4` | Idle charge - actuator opening decrease gradient limitation with DRIVE or REVERSE engaged  ✓ |
| `ip_isapwm_dri_lgrd_inc__tco` | table | `0x7A5CC` | `0xA5CC` | 6 | u16 le | `0.0061034929*X-0.0000034929165` | Y: `ldpm_tco_4` | Idle charge - actuator opening increase gradient limitation with DRIVE or REVERSE engaged  ✓ |
| `ip_isapwm_ecf_add__ecfpwm` | table | `0x7A5D8` | `0xA5D8` | 6 | u16 le | `0.0061035142*X` | Y: `ldp_ecfpwm_ecf__isapwm_ecf_add` | Idle actuator duty cycle modifier during electric coolant fan activation  ✓ |
| `ip_isapwm_hpa__n_32` | table | `0x7A5E4` | `0xA5E4` | 4 | u16 le | `0.0061035142*X` | Y: `ldp_n_32__isapwm_hpa` |   ✓ |
| `ip_isapwm_ini_i_st__tco` | table | `0x7A5EC` | `0xA5EC` | 8 | u16 le | `0.0015258789*X-50.0` | Y: `ldpm_tco_3` | Initialisation value at start for I component of idle controller  ✓ |
| `ip_isapwm_n_sp_min__n__sp_dif_vb` | table | `0x7A5FC` | `0xA5FC` | 4 × 4 | u16 le | `0.0061034929*X-0.0000034929165` | X: `ldp_n_sp_dif__isapwm_n_sp_min`, Y: `ldp_n_32__isapwm_n_sp_min` |   ✓ |
| `ip_isapwm_neg_i_is__n_dif_kor` | table | `0x7A61C` | `0xA61C` | 8 | u16 le | `0.0015258789*X-50.0` | Y: `ldpm_n_dif_cor_2` | I component of idle controller away from N_SP_IS  ✓ |
| `ip_isapwm_pos_i_is__n_dif_cor` | table | `0x7A62C` | `0xA62C` | 8 | u16 le | `0.0015258789*X-50.0` | Y: `ldpm_n_dif_cor_2` | I component of idle controller towards N_SP_IS  ✓ |
| `ip_isapwm_pvs__pvs__n` | table | `0x7A63C` | `0xA63C` | 12 × 12 | u16 le | `0.0015258789*X` | X: `ldpm_n_32_3`, Y: `ldpm_pvs_2` | Idle speed control valve duty cycle based on accelerator pedal input  ✓ |
| `ip_isapwm_pvs_add_low_n__n_dif__` | table | `0x7A75C` | `0xA75C` | 4 × 4 | u16 le | `0.0015258789*X` | X: `ldpm_n_grd_1`, Y: `ldpm_n_dif_1` |   ✓ |
| `ip_isapwm_sap__n` | table | `0x7A77C` | `0xA77C` | 4 | u16 le | `0.0061035142*X` | Y: `ldpm_n_32_11` |   ✓ |
| `ip_isapwm_sap_tra__n` | table | `0x7A784` | `0xA784` | 4 | u16 le | `0.0061035142*X-200.0` | Y: `ldpm_n_32_11` |   ✓ |
| `ip_isapwm_sp_amp_cor_st__fac_amp` | table | `0x7A78C` | `0xA78C` | 6 × 4 | u16 le | `0.0015258789*X-50.0` | X: `ldpm_n_22`, Y: `ldp_fac_amp__isapwm_sp_amp_cor_s` |   ✓ |
| `ip_isapwm_sp_st__tco__n` | table | `0x7A7BC` | `0xA7BC` | 8 × 4 | u16 le | `0.0015258789*X` | X: `ldpm_n_22`, Y: `ldpm_tco_3` | Idle speed valve opening during engine start  ✓ |
| `ip_isapwm_tia_add__tia` | table | `0x7A83C` | `0xA83C` | 4 | u16 le | `0.0061035142*X-200.0` | Y: `ldp_tia__isapwm_tia_add` |   ✓ |
| `ip_isapwm_tia_fac__tia` | table | `0x7A844` | `0xA844` | 6 | u16 le | `0.000030517585*X` | Y: `ldpm_tia_1` | Intake air temperature correction factor  ✓ |
| `ip_isapwm_toil_add__toil` | table | `0x7A850` | `0xA850` | 6 | u16 le | `0.0061035142*X-200.0` | Y: `ldp_toil__isapwm_toil_add` |   ✓ |
| `ip_isapwm_vo_add__tco__vo` | table | `0x7A85C` | `0xA85C` | 8 × 8 | u16 le | `0.0061035142*X-200.0` | X: `ldpm_vo_2`, Y: `ldpm_tco_16` |   ✓ |
| `ip_isapwm_vs_at__vs__n_dif` | table | `0x7A8DC` | `0xA8DC` | 4 × 4 | u16 le | `-0.0061035156*X` | X: `ldp_n_dif__isapwm_vs_at`, Y: `ldp_vs__isapwm_vs_at` |   ✓ |
| `ip_isapwm_vs_fil_amt__vs__n_dif` | table | `0x7A8FC` | `0xA8FC` | 4 × 4 | u16 le | `0.0061035142*X-200.0` | X: `ldp_n_dif__isapwm_vs_fil_amt`, Y: `ldp_vs_fil__isapwm_vs_fil_amt` |   ✓ |
| `ip_maf_max_isa__pq_turb_sys` | table | `0x7AD6A` | `0xAD6A` | 6 | u16 le | `0.25*X` | Y: `ldpm_pq_turb_sys_1` |   ✓ |
| `ip_n_sp_add_ch_2__tco_st__km_ctr` | table | `0x7B5D4` | `0xB5D4` | 8 × 4 | u16 le | `0.03125*X` | X: `ldpm_km_ctr_1`, Y: `ldpm_tco_st_3` |   ✓ |
| `ip_n_sp_add_cha_cdn_bat__cha_cdn` | table | `0x7B614` | `0xB614` | 6 | u16 le | `0.03125*X` | Y: `ldpm_cha_cdn_bat_1` | Nominal idle speed offset with catalyst heating function active  ✓ |
| `ip_n_sp_add_heat__tco` | table | `0x7B638` | `0xB638` | 6 | u16 le | `0.25*X` | Y: `ldpm_tco_4` |   ✓ |
| `ip_n_sp_add_pste__ang_pste__toil` | table | `0x7B644` | `0xB644` | 6 × 4 | u16 le | `0.03125*X` | X: `ldp_toil__n_sp_add_pste`, Y: `ldp_ang_pste__n_sp_add_pste` |   ✓ |
| `ip_n_sp_is__tco` | table | `0x7B674` | `0xB674` | 6 | u16 le | `0.25*X` | Y: `ldpm_tco_4` | Nominal idle speed without additional load on the engine  ✓ |
| `ip_t_ch_2_n_sp__tco_st__km_ctr` | table | `0x7BC62` | `0xBC62` | 8 × 4 | u16 le | `0.1*X` | X: `ldpm_km_ctr_1`, Y: `ldpm_tco_st_2` |   ✓ |
| `ip_tqi_max_isa_diag__isapwm` | table | `0x7E8C4` | `0xE8C4` | 4 | u16 le | `0.031219482*X-1023.0` | Y: `ldpm_isapwm_1` |   ✓ |
| `ip_tqi_min_isa_diag__isapwm` | table | `0x7E8CC` | `0xE8CC` | 4 | u16 le | `0.031219482*X-1023.0` | Y: `ldpm_isapwm_1` |   ✓ |
| `ip_fac_pq_isa_mon` | table | `0x7EC68` | `0xEC68` | 4 | u8 le | `0.0078125*X` | Y: `ldp_isapwm__fac_pq_isa_mon` |   ✓ |
| `ip_maf_max_isa_mon` | table | `0x7EE0A` | `0xEE0A` | 6 | u16 le | `0.25*X` | Y: `ldp_pq_turb_sys_mon__fac_pq_isa` |   ✓ |
