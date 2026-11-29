# Injection

161 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `t_soi_as` | constant | `0x700A0` | `0x00A0` | scalar | u8 le | `6.0*X` |  | Start of injection offset  ✓ |
| `t_ti_as_0` | constant | `0x700A3` | `0x00A3` | scalar | u8 le | `0.0078125*X` |  | Injection time multiplier - Cyl 1  ✓ |
| `t_ti_as_1` | constant | `0x700A4` | `0x00A4` | scalar | u8 le | `0.0078125*X` |  | Injection time multiplier - Cyl 5  ✓ |
| `t_ti_as_2` | constant | `0x700A5` | `0x00A5` | scalar | u8 le | `0.0078125*X` |  | Injection time multiplier - Cyl 3  ✓ |
| `t_ti_as_3` | constant | `0x700A6` | `0x00A6` | scalar | u8 le | `0.0078125*X` |  | Injection time multiplier - Cyl 6  ✓ |
| `t_ti_as_4` | constant | `0x700A7` | `0x00A7` | scalar | u8 le | `0.0078125*X` |  | Injection time multiplier - Cyl 2  ✓ |
| `t_ti_as_5` | constant | `0x700A8` | `0x00A8` | scalar | u8 le | `0.0078125*X` |  | Injection time multiplier - Cyl 4  ✓ |
| `c_crlc_dly_ad` | constant | `0x700EE` | `0x00EE` | scalar | u16 le | `0.000015258789*X` |  |   ✓ |
| `c_crlc_sum_ti_ad_add` | constant | `0x70100` | `0x0100` | scalar | u16 le | `0.00390625*X` |  |   ✓ |
| `c_crlc_sum_ti_ad_fac` | constant | `0x70102` | `0x0102` | scalar | u16 le | `0.00390625*X` |  |   ✓ |
| `c_cycnr_st_tipr_fac_st_es` | constant | `0x70126` | `0x0126` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_maf_ti_ad_max` | constant | `0x70780` | `0x0780` | scalar | u16 le | `0.25*X` |  |   ✓ |
| `c_n_ti_ad_add_max` | constant | `0x707C0` | `0x07C0` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_n_ti_ad_fac_min` | constant | `0x707C2` | `0x07C2` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_t_ti_ad_1` | constant | `0x7090E` | `0x090E` | scalar | u16 le | `0.1*X000` |  |   ✓ |
| `c_t_ti_ad_1_cat_var` | constant | `0x70910` | `0x0910` | scalar | u16 le | `0.1*X000` |  |   ✓ |
| `c_ti_ad_add_max` | constant | `0x7094A` | `0x094A` | scalar | u16 le | `0.004*X-131.072` |  | Maximum value of lambda adaptation additive factor  ✓ |
| `c_ti_ad_add_min` | constant | `0x7094C` | `0x094C` | scalar | u16 le | `0.004*X-131.072` |  | Minimum value of lambda adaptation additive factor  ✓ |
| `c_ti_ad_add_mmv_dif` | constant | `0x7094E` | `0x094E` | scalar | u16 le | `0.0053333333*X` |  |   ✓ |
| `c_ti_ad_fac_fsd_ld` | constant | `0x70950` | `0x0950` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_ti_ad_fac_max` | constant | `0x70952` | `0x0952` | scalar | u16 le | `0.0015258789*X-50.0` |  | Maximum value of lambda adaptation multiplicative factor  ✓ |
| `c_ti_ad_fac_min` | constant | `0x70954` | `0x0954` | scalar | u16 le | `0.0015258789*X-50.0` |  | Minimum value of lambda adaptation multiplicative factor  ✓ |
| `c_ti_ad_fac_mmv_dif` | constant | `0x70956` | `0x0956` | scalar | u16 le | `0.0015260186*X` |  |   ✓ |
| `c_ti_ad_max_cyl_lam` | constant | `0x70958` | `0x0958` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_ti_ad_min_cyl_lam` | constant | `0x7095A` | `0x095A` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_ti_add_wf_max_sa_diag` | constant | `0x7095C` | `0x095C` | scalar | u16 le | `0.0053333333*X` |  |   ✓ |
| `c_ti_add_wf_tra` | constant | `0x7095E` | `0x095E` | scalar | u16 le | `0.0053333333*X` |  |   ✓ |
| `c_ti_cor_cop` | constant | `0x70960` | `0x0960` | scalar | u16 le | `0.00024414063*X` |  | Injection time correction in case of catalyst overheating prevention activation with fuel shut-off out of vehicle speed limitation  ✓ |
| `c_ti_cor_eol` | constant | `0x70962` | `0x0962` | scalar | u16 le | `0.00024414267*X` |  |   ✓ |
| `c_ti_cor_vs_max` | constant | `0x70964` | `0x0964` | scalar | u16 le | `0.00024414063*X` |  |   ✓ |
| `c_ti_fac_vls_afl_eol` | constant | `0x70966` | `0x0966` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_ti_fac_vls_afr_eol` | constant | `0x70968` | `0x0968` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_ti_max_cyl_lam` | constant | `0x7096A` | `0x096A` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_ti_min_cyl_lam` | constant | `0x7096C` | `0x096C` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_ti_min_iv` | constant | `0x7096E` | `0x096E` | scalar | u16 le | `0.0053333333*X` |  | Minimum injection time  ✓ |
| `c_fac_cor_pu_wf` | constant | `0x70B56` | `0x0B56` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_fac_cor_puc_wf` | constant | `0x70B57` | `0x0B57` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_maf_ti_ad_add_max` | constant | `0x70BD7` | `0x0BD7` | scalar | u8 le | `5.4470588*X` |  |   ✓ |
| `c_maf_ti_ad_fac_min` | constant | `0x70BD8` | `0x0BD8` | scalar | u8 le | `5.4470588*X` |  |   ✓ |
| `c_n_max_eoi_ti_tra` | constant | `0x70BF9` | `0x0BF9` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_max_hys_ti_cor` | constant | `0x70C01` | `0x0C01` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_min_ti_ad_fsd` | constant | `0x70C1B` | `0x0C1B` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_soi_cam_diag` | constant | `0x70C4D` | `0x0C4D` | scalar | u8 le | `6.0*X-180.0` |  | Start of injection phase out of start for nominal injection time with camshaft signal missing  ✓ |
| `c_t_ti_tra_pas` | constant | `0x70CC8` | `0x0CC8` | scalar | u8 le | `10.0*X` |  |   ✓ |
| `c_tco_min_ti_amt` | constant | `0x70D0A` | `0x0D0A` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tco_min_ti_asr` | constant | `0x70D0B` | `0x0D0B` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tco_ti_ad_min` | constant | `0x70D26` | `0x0D26` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tco_tipr_syn` | constant | `0x70D27` | `0x0D27` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_ti_ad_cor_crlc` | constant | `0x70D33` | `0x0D33` | scalar | u8 le | `0.00390625*X` |  | Correlation factor for adaptative learning out of idle with LV_AUTH_LAM_AD_CP = 1 or LV_AUTH_LAM_i_AD_LEARN_CP = 0  ✓ |
| `c_ti_ad_cor_crlc_cp` | constant | `0x70D34` | `0x0D34` | scalar | u8 le | `0.00390625*X` |  | Correlation factor for adaptative learning in NORMAL operation of evaporative emissions control  ✓ |
| `c_ti_ad_cor_crlc_is` | constant | `0x70D35` | `0x0D35` | scalar | u8 le | `0.00390625*X` |  | Correlation factor for adaptative learning in idle with LV_AUTH_LAM_AD_CP = 1 or LV_AUTH_LAM_i_AD_LEARN_CP = 0  ✓ |
| `c_ti_cr_fast_wf_is` | constant | `0x70D36` | `0x0D36` | scalar | u8 le | `0.0019531373*X` |  |   ✓ |
| `c_ti_cr_neg_slow_wf` | constant | `0x70D37` | `0x0D37` | scalar | u8 le | `0.00048823529*X` |  |   ✓ |
| `c_ti_cr_slow_wf` | constant | `0x70D38` | `0x0D38` | scalar | u8 le | `0.00048823529*X` |  |   ✓ |
| `c_ti_dec_cop` | constant | `0x70D39` | `0x0D39` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_ti_lgrd_ch_wup` | constant | `0x70D3A` | `0x0D3A` | scalar | u8 le | `0.00048827559*X-0.00000027559055` |  |   ✓ |
| `c_ti_lgrd_cop_step_2` | constant | `0x70D3B` | `0x0D3B` | scalar | u8 le | `0.0039062746*X-0.000000024606299` |  |   ✓ |
| `c_ti_min_cop` | constant | `0x70D3C` | `0x0D3C` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_ti_vls_down_afl_diag` | constant | `0x70D3D` | `0x0D3D` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_ti_vls_down_afr_diag` | constant | `0x70D3E` | `0x0D3E` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_tia_ti_ad_max` | constant | `0x70D51` | `0x0D51` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_t_dly_ad_max` | constant | `0x70E7C` | `0x0E7C` | scalar | s16 le | `0.019531548*X-0.010234226` |  | Maximum limit of AD-share  ✓ |
| `c_t_dly_ad_min` | constant | `0x70E7E` | `0x0E7E` | scalar | s16 le | `0.019531548*X-0.010234226` |  | Minimum limit of AD-share  ✓ |
| `c_ti_add_wf_min_sa_diag` | constant | `0x70E84` | `0x0E84` | scalar | s16 le | `0.0053333333*X` |  |   ✓ |
| `id_fac_ti_ris__cycnr` | table | `0x7594C` | `0x594C` | 16 | u8 le | `0.0078125*X` |  |   ✓ |
| `id_fac_ti_rpl__cycnr` | table | `0x7595C` | `0x595C` | 16 | u8 le | `0.0078125*X` |  |   — |
| `id_ti_tco_neg_wf__tco` | table | `0x75F1F` | `0x5F1F` | 8 | u8 le | `0.015625*X` | Y: `ldpm_tco_21` | Basic amount of wall - applied fuel film  ✓ |
| `id_ti_tco_pos_wf__tco` | table | `0x75F27` | `0x5F27` | 8 | u8 le | `0.015625*X` | Y: `ldpm_tco_21` | Basic amount of fuel at fuel feed re-starting  ✓ |
| `ip_cast_cycnr_st_ast__n__maf` | table | `0x76450` | `0x6450` | 6 × 6 | u8 le | `1.0*X` | X: `ldp_maf__cast_cycnr_st_ast`, Y: `ldp_n_32__cast_cycnr_st_ast` |   ✓ |
| `ip_eoi_ti_tra_ivvt__n__cam_av_in` | table | `0x76647` | `0x6647` | 6 × 6 | u8 le | `6.0*X+180.0` | X: `ldp_cam_av_in__eoi_ti_tra_ivvt`, Y: `ldpm_n_32_5` |   ✓ |
| `ip_eoi_tipr__tco` | table | `0x7666B` | `0x666B` | 8 | u8 le | `-6.0*X+540.0` | Y: `ldpm_tco_3` | End of injection phase for nominal injection time  ✓ |
| `ip_fac_ti_cat_var__tco` | table | `0x76C21` | `0x6C21` | 2 | u8 le | `0.00390625*X` | Y: `ldp_tco__fac_ti_cat_var` |   ✓ |
| `ip_fac_ti_map_wf__map` | table | `0x76C23` | `0x6C23` | 4 | u8 le | `0.00390625*X` | Y: `ldp_map__fac_ti_map_wf` |   ✓ |
| `ip_maf_ti_ad_max__n` | table | `0x77AEE` | `0x7AEE` | 6 | u8 le | `5.4470588*X` | Y: `ldpm_n_32_30` |   ✓ |
| `ip_maf_ti_ad_min__n` | table | `0x77AF4` | `0x7AF4` | 6 | u8 le | `5.4470588*X` | Y: `ldpm_n_32_30` |   ✓ |
| `ip_rest__t_es` | table | `0x7802D` | `0x802D` | 8 | u8 le | `0.00390625*X` | Y: `ldp_t_es__rest` |   ✓ |
| `ip_soi_st__n__ti` | table | `0x78045` | `0x8045` | 4 × 4 | u8 le | `6.0*X-180.0` | X: `ldp_ti__soi_st`, Y: `ldp_n__soi_st` | Start of injection phase at start for nominal injection time  ✓ |
| `ip_soi_tco_1_is__n__ti` | table | `0x78055` | `0x8055` | 6 × 6 | u8 le | `6.0*X-180.0` | X: `ldpm_ti_tot_2`, Y: `ldpm_n_2` | Start of injection phase out of start for nominal injection time  ✓ |
| `ip_soi_tco_1_pl__n__ti` | table | `0x78079` | `0x8079` | 8 × 10 | u8 le | `6.0*X-180.0` | X: `ldpm_ti_tot_1`, Y: `ldpm_n_1` | Start of injection phase offset versus coolant temperature, out of start for nominal injection time  ✓ |
| `ip_soi_tco_2_is__n__ti` | table | `0x780C9` | `0x80C9` | 6 × 6 | u8 le | `6.0*X-180.0` | X: `ldpm_ti_tot_2`, Y: `ldpm_n_2` |   ✓ |
| `ip_soi_tco_2_pl__n__ti` | table | `0x780ED` | `0x80ED` | 8 × 10 | u8 le | `6.0*X-180.0` | X: `ldpm_ti_tot_1`, Y: `ldpm_n_1` |   ✓ |
| `ip_ti_ad_add_fac__tco__ti_ad_add` | table | `0x786D1` | `0x86D1` | 5 × 5 | u8 le | `0.00390625*X` | X: `ldp_ti_ad_add_mmv`, Y: `ldpm_tco_9` | Multiplicative factor on additive adaptative learning during warm-up  ✓ |
| `ip_ti_ad_fac_fac__tco__ti_ad_fac` | table | `0x786EA` | `0x86EA` | 5 × 5 | u8 le | `0.00390625*X` | X: `ldp_ti_ad_fac_mmv`, Y: `ldpm_tco_9` | Multiplicative factor on multiplicative adaptative learning during warm-up  ✓ |
| `ip_ti_add_cop_step_2__n__maf` | table | `0x78703` | `0x8703` | 10 × 8 | u8 le | `0.00390625*X` | X: `ldpm_maf_11`, Y: `ldpm_n_32_4` |   ✓ |
| `ip_ti_add_dly__vb` | table | `0x78753` | `0x8753` | 8 | u8 le | `0.032*X` | Y: `ldpm_vb_1` | Injector dead time correction  ✓ |
| `ip_ti_cast__tia__tco` | table | `0x7875B` | `0x875B` | 2 × 8 | u8 le | `0.015625*X` | X: `ldpm_tco_3`, Y: `ldp_tia__ti_cast` | Initialized value for post-start enrichment factor  ✓ |
| `ip_ti_cast_rest__tco` | table | `0x7876B` | `0x876B` | 8 | u8 le | `0.0039062993*X-0.0000063092913` | Y: `ldpm_tco_3` |   ✓ |
| `ip_ti_ch__n__maf` | table | `0x78773` | `0x8773` | 8 × 8 | u8 le | `0.00390625*X` | X: `ldpm_maf_9`, Y: `ldpm_n_32_20` | Catalyst heating correction for nominal injection time versus engine operating point  ✓ |
| `ip_ti_cop_nr_1_1__n__maf` | table | `0x787B3` | `0x87B3` | 10 × 8 | u8 le | `0.00390625*X` | X: `ldpm_maf_11`, Y: `ldpm_n_32_4` | Injection time correction versus engine operating point for catalyst overheating prevention. Table 1 - Bank 1  ✓ |
| `ip_ti_cop_nr_1_2__n__maf` | table | `0x78803` | `0x8803` | 10 × 8 | u8 le | `0.00390625*X` | X: `ldpm_maf_11`, Y: `ldpm_n_32_4` | Injection time correction versus engine operating point for catalyst overheating prevention. Table 1 - Bank 2  ptr |
| `ip_ti_cop_nr_2_1__n__maf` | table | `0x78853` | `0x8853` | 10 × 8 | u8 le | `0.00390625*X` | X: `ldpm_maf_11`, Y: `ldpm_n_32_4` | Injection time correction versus engine operating point for catalyst overheating prevention. Table 2 - Bank 1  ptr |
| `ip_ti_cop_nr_2_2__n__maf` | table | `0x788A3` | `0x88A3` | 10 × 8 | u8 le | `0.00390625*X` | X: `ldpm_maf_11`, Y: `ldpm_n_32_4` | Injection time correction versus engine operating point for catalyst overheating prevention. Bank 2 - Table 2  ptr |
| `ip_ti_cop_nr_3_1__n__maf` | table | `0x788F3` | `0x88F3` | 10 × 8 | u8 le | `0.00390625*X` | X: `ldpm_maf_11`, Y: `ldpm_n_32_4` | Injection time correction versus engine operating point for catalyst overheating prevention. Table 3 - Bank 1  ptr |
| `ip_ti_cop_nr_3_2__n__maf` | table | `0x78943` | `0x8943` | 10 × 8 | u8 le | `0.00390625*X` | X: `ldpm_maf_11`, Y: `ldpm_n_32_4` | Injection time correction versus engine operating point for catalyst overheating prevention. Table 3 - Bank 2  ptr |
| `ip_ti_cop_nr_4_1__n__maf` | table | `0x78993` | `0x8993` | 10 × 8 | u8 le | `0.00390625*X` | X: `ldpm_maf_11`, Y: `ldpm_n_32_4` | Injection time correction versus engine operating point for catalyst overheating prevention. Table 4 - Bank 1  ptr |
| `ip_ti_cop_nr_4_2__n__maf` | table | `0x789E3` | `0x89E3` | 10 × 8 | u8 le | `0.00390625*X` | X: `ldpm_maf_11`, Y: `ldpm_n_32_4` | Injection time correction versus engine operating point for catalyst overheating prevention. Table 4 - Bank 2  ptr |
| `ip_ti_cop_nr_5_1__n__maf` | table | `0x78A33` | `0x8A33` | 10 × 8 | u8 le | `0.00390625*X` | X: `ldpm_maf_11`, Y: `ldpm_n_32_4` | Injection time correction versus engine operating point for catalyst overheating prevention. Table 5 - Bank 1  ptr |
| `ip_ti_cop_nr_5_2__n__maf` | table | `0x78A83` | `0x8A83` | 10 × 8 | u8 le | `0.00390625*X` | X: `ldpm_maf_11`, Y: `ldpm_n_32_4` | Injection time correction versus engine operating point for catalyst overheating prevention. Table 5 - Bank 2  ptr |
| `ip_ti_cr_cast__cyc__tco` | table | `0x78AD3` | `0x8AD3` | 6 × 8 | u8 le | `0.00390625*X` | X: `ldpm_tco_3`, Y: `ldp_cyc__ti_cr_cast` | Gradual reduction of fuel enrichment after engine start  ✓ |
| `ip_ti_cr_cst__cyc__tco` | table | `0x78B03` | `0x8B03` | 4 × 8 | u8 le | `0.00390625*X` | X: `ldpm_tco_3`, Y: `ldp_cyc__ti_cr_cst` | Gradual reduction of fuel enrichment at engine start  ✓ |
| `ip_ti_cr_neg_fast_wf__n` | table | `0x78B23` | `0x8B23` | 8 | u8 le | `0.0019531373*X` | Y: `ldpm_n_32_9` |   ✓ |
| `ip_ti_cr_pos_fast_wf__n` | table | `0x78B2B` | `0x8B2B` | 8 | u8 le | `0.0019531373*X` | Y: `ldpm_n_32_9` |   ✓ |
| `ip_ti_cst_amp_cor__fac_amp` | table | `0x78B33` | `0x8B33` | 6 | u8 le | `0.0078125*X` | Y: `ldp_fac_amp__ti_cst_amp_cor` |   ✓ |
| `ip_ti_fac_fast_wf__maf__n` | table | `0x78B39` | `0x8B39` | 8 × 8 | u8 le | `0.0078125*X` | X: `ldpm_n_32_9`, Y: `ldpm_maf_7` |   ✓ |
| `ip_ti_fac_n_maf__n__maf` | table | `0x78B79` | `0x8B79` | 8 × 8 | u8 le | `0.00390625*X` | X: `ldp_maf__ti_fac_n_maf`, Y: `ldp_n_32__ti_fac_n_maf` |   ✓ |
| `ip_ti_fac_neg_fast_wf__maf__n` | table | `0x78BB9` | `0x8BB9` | 8 × 8 | u8 le | `0.0078125*X` | X: `ldpm_n_32_9`, Y: `ldpm_maf_7` |   ✓ |
| `ip_ti_fac_neg_slow_wf__maf__n` | table | `0x78BF9` | `0x8BF9` | 8 × 8 | u8 le | `0.0078125*X` | X: `ldpm_n_32_9`, Y: `ldpm_maf_7` |   ✓ |
| `ip_ti_fac_slow_wf__maf__n` | table | `0x78C39` | `0x8C39` | 8 × 8 | u8 le | `0.0078125*X` | X: `ldpm_n_32_9`, Y: `ldpm_maf_7` |   ✓ |
| `ip_ti_fac_tco__tco` | table | `0x78C79` | `0x8C79` | 3 | u8 le | `0.00390625*X` | Y: `ldp_tco__ti_fac_tco` |   ✓ |
| `ip_ti_fac_tia_toil__tia__toil` | table | `0x78C7C` | `0x8C7C` | 6 × 6 | u8 le | `0.0078125*X` | X: `ldp_toil__ti_fac_tia_toil`, Y: `ldp_tia__ti_fac_tia_toil` |   ✓ |
| `ip_ti_fl__n` | table | `0x78CA0` | `0x8CA0` | 16 | u8 le | `0.0039058823*X-0.5` | Y: `ldpm_n_11` | Full load enrichment factor for nominal injection time  ✓ |
| `ip_ti_inc_cop__iga_dif__t` | table | `0x78CB0` | `0x8CB0` | 4 × 4 | u8 le | `0.00048827559*X-0.00000027559055` | X: `ldp_t__ti_inc_cop`, Y: `ldp_iga_dif__ti_inc_cop` | Injection time change limitation in case of activation or deactivation of catalyst overheating prevention function  ✓ |
| `ip_ti_is__n_dif_cor` | table | `0x78CC0` | `0x8CC0` | 6 | u8 le | `0.0039058823*X-0.5` | Y: `ldp_n_dif_cor__ti_is` | Idle speed correction for nominal injection time  ✓ |
| `ip_ti_pvs__pvs__n` | table | `0x78CC6` | `0x8CC6` | 12 × 8 | u8 le | `0.1285*X` | X: `ldpm_n_32_9`, Y: `ldpm_pvs_4` |   ✓ |
| `ip_ti_pvs_cr_ae__n` | table | `0x78D26` | `0x8D26` | 8 | u8 le | `0.00390625*X` | Y: `ldpm_n_32_9` |   ✓ |
| `ip_ti_pvs_cr_pur__n` | table | `0x78D2E` | `0x8D2E` | 8 | u8 le | `0.00390625*X` | Y: `ldpm_n_32_9` |   ✓ |
| `ip_ti_pvs_tco_fac__tco` | table | `0x78D36` | `0x8D36` | 8 | u8 le | `0.031247059*X` | Y: `ldpm_tco_10` |   ✓ |
| `ip_ti_pvs_vo_fac__vo` | table | `0x78D3E` | `0x8D3E` | 8 | u8 le | `0.0078125*X` | Y: `ldpm_vo_1` |   ✓ |
| `ip_ti_sawup__n__maf` | table | `0x78D46` | `0x8D46` | 8 × 8 | u8 le | `0.00390625*X` | X: `ldp_maf__ti_sawup`, Y: `ldp_n_32__ti_sawup` |   ✓ |
| `ip_ti_st_rest__tco` | table | `0x78D86` | `0x8D86` | 8 | u8 le | `0.0039062993*X-0.0000063092913` | Y: `ldpm_tco_3` | Re-start correction factor for cranking injection time  ✓ |
| `ip_ti_tco_ch__tco` | table | `0x78D8E` | `0x8D8E` | 8 | u8 le | `0.0078125*X` | Y: `ldpm_tco_7` | Catalyst heating correction for nominal injection time versus coolant temperature out of idle  ✓ |
| `ip_ti_tco_ch_is__tco` | table | `0x78D96` | `0x8D96` | 8 | u8 le | `0.0078125*X` | Y: `ldpm_tco_7` | Catalyst heating correction for nominal injection time versus coolant temperature in idle  ✓ |
| `ip_ti_tco_neg_fast_wf__n__tco` | table | `0x78D9E` | `0x8D9E` | 8 × 8 | u8 le | `0.5*X` | X: `ldpm_tco_10`, Y: `ldpm_n_32_9` |   ✓ |
| `ip_ti_tco_neg_wf__n__tco` | table | `0x78DDE` | `0x8DDE` | 8 × 8 | u8 le | `1.0*X` | X: `ldpm_tco_10`, Y: `ldpm_n_32_9` |   ✓ |
| `ip_ti_tco_pos_fast_wf__n__tco` | table | `0x78E1E` | `0x8E1E` | 8 × 8 | u8 le | `0.5*X` | X: `ldpm_tco_10`, Y: `ldpm_n_32_9` |   ✓ |
| `ip_ti_tco_pos_wf__n__tco` | table | `0x78E5E` | `0x8E5E` | 8 × 8 | u8 le | `1.0*X` | X: `ldpm_tco_10`, Y: `ldpm_n_32_9` |   ✓ |
| `ip_ti_tco_sawup__tco__km_ctr` | table | `0x78E9E` | `0x8E9E` | 8 × 4 | u8 le | `0.0078125*X` | X: `ldpm_km_ctr_1`, Y: `ldpm_tco_1` |   ✓ |
| `ip_ti_tco_sawup_is__tco__km_ctr` | table | `0x78EBE` | `0x8EBE` | 8 × 4 | u8 le | `0.0078125*X` | X: `ldpm_km_ctr_1`, Y: `ldpm_tco_1` |   ✓ |
| `ip_ti_tra_fac__tco__tia` | table | `0x78F0E` | `0x8F0E` | 4 × 4 | u8 le | `0.0078125*X` | X: `ldp_tia__ti_tra_fac`, Y: `ldp_tco__ti_tra_fac` |   ✓ |
| `ip_ti_vo_fast_wf__vo` | table | `0x78F1E` | `0x8F1E` | 8 | u8 le | `0.0078125*X` | Y: `ldpm_vo_1` |   ✓ |
| `ip_ti_vo_slow_wf__vo` | table | `0x78F26` | `0x8F26` | 8 | u8 le | `0.0078125*X` | Y: `ldpm_vo_1` |   ✓ |
| `ip_ti_vo_wup__tco__vo` | table | `0x78F2E` | `0x8F2E` | 8 × 8 | u8 le | `0.0078125*X` | X: `ldpm_vo_2`, Y: `ldpm_tco_16` | Coolant temperature and valve overlap dependent warm up correction for injection time  ✓ |
| `ip_ti_wup__n__maf` | table | `0x78F6E` | `0x8F6E` | 8 × 8 | u8 le | `0.00390625*X` | X: `ldpm_maf_9`, Y: `ldpm_n_32_20` | Warm up correction for injection time  ✓ |
| `ip_tipr_fac_st_es__tco` | table | `0x78FBE` | `0x8FBE` | 8 | u8 le | `0.00390625*X` | Y: `ldpm_tco_3` | Weighting factor of pre injection time basic value in case of transition from engine start to engine stopped  ✓ |
| `id_state_iv_mon2__idx` | table | `0x7934E` | `0x934E` | 10 | u16 le | `1.0*X` | Y: `ldpm_tst_rec_idx_mon2` | Monitor injectors state in the last cycle  ✓ |
| `id_t_ch_ti_cat_var__tco_st` | table | `0x79372` | `0x9372` | 8 | u16 le | `0.1*X` | Y: `ldpm_tco_st_5` |   ✓ |
| `id_ti_cor_cyl_off__n` | table | `0x794EE` | `0x94EE` | 4 | u16 le | `0.00024414063*X` | Y: `ldp_n_32__ti_cor_cyl_off` |   ✓ |
| `id_ti_dec_wf__n` | table | `0x794F6` | `0x94F6` | 8 | u16 le | `0.0053333333*X` | Y: `ldpm_n_32_49` | Decrease of wall film  ✓ |
| `id_ti_inc_wf__n` | table | `0x79506` | `0x9506` | 8 | u16 le | `0.0053333333*X` | Y: `ldpm_n_32_49` | Increase of wall film  ✓ |
| `ip_nr_ti_cop__iga_dif` | table | `0x7B6A0` | `0xB6A0` | 5 | u16 le | `0.00390625*X` | Y: `ldp_iga_dif__nr_ti_cop` | Active ti_cop table for catalyst overheating prevention  ✓ |
| `ip_t_ch_ti__tco_st__km_ctr` | table | `0x7BCB4` | `0xBCB4` | 8 × 4 | u16 le | `0.1*X` | X: `ldpm_km_ctr_1`, Y: `ldpm_tco_st_5` | Duration after start to switch on the injection time correction for catalyst heating function  ✓ |
| `ip_ti_ad_cyl__vls_dif_val` | table | `0x7D2F4` | `0xD2F4` | 8 | u16 le | `0.0015258789*X-50.0` | Y: `ldp_vls_dif_val__ti_ad_cyl` |   ✓ |
| `ip_ti_amp_cor__fac_amp` | table | `0x7D3A4` | `0xD3A4` | 6 | u16 le | `0.000030518044*X` | Y: `ldp_fac_amp__ti_amp_cor` |   ✓ |
| `ip_ti_cat_var__n__maf` | table | `0x7D3B0` | `0xD3B0` | 6 × 6 | u16 le | `0.00024324786*X` | X: `ldp_maf__ti_cat_var`, Y: `ldp_n_32__ti_cat_var` |   ✓ |
| `ip_ti_cst__n__tco` | table | `0x7D3F8` | `0xD3F8` | 3 × 8 | u16 le | `0.0053333333*X` | X: `ldpm_tco_3`, Y: `ldpm_n_6` | Cranking injection time basic value  ✓ |
| `ip_ti_cyl__vls_dif_val` | table | `0x7D428` | `0xD428` | 6 | u16 le | `0.0015258789*X-50.0` | Y: `ldp_vls_dif_val__ti_cyl` |   ✓ |
| `ip_ti_fac_ch_at__tco__t_ast` | table | `0x7D434` | `0xD434` | 8 × 8 | u16 le | `0.00024414063*X+0.5` | X: `ldpm_t_ast_4`, Y: `ldpm_tco_7` | Minimum value of catalyst heating correction for nominal injection time  ✓ |
| `ip_ti_fac_ch_mt__tco__t_ast` | table | `0x7D4B4` | `0xD4B4` | 8 × 8 | u16 le | `0.00024414063*X+0.5` | X: `ldpm_t_ast_4`, Y: `ldpm_tco_7` |   ✓ |
| `ip_ti_fac_sawup_at__tco__t_ast` | table | `0x7D534` | `0xD534` | 8 × 8 | u16 le | `0.00024414063*X+0.5` | X: `ldpm_t_ast_3`, Y: `ldpm_tco_1` |   ✓ |
| `ip_ti_fac_sawup_mt__tco__t_ast` | table | `0x7D5B4` | `0xD5B4` | 8 × 8 | u16 le | `0.00024414063*X+0.5` | X: `ldpm_t_ast_3`, Y: `ldpm_tco_1` |   ✓ |
| `ip_ti_fast_wf_thd_min__tco` | table | `0x7D634` | `0xD634` | 4 | u16 le | `0.0053333333*X` | Y: `ldpm_tco_18` |   ✓ |
| `ip_ti_lgrd_ast__tco` | table | `0x7D63C` | `0xD63C` | 8 | u16 le | `0.0053333333*X+6.9388939e-018` | Y: `ldpm_tco_3` | Change limitation between cranking injection time and nominal injection time (x Segment)  ✓ |
| `ip_ti_slow_wf_thd_min__tco` | table | `0x7D64C` | `0xD64C` | 4 | u16 le | `0.0053333333*X` | Y: `ldpm_tco_18` |   ✓ |
| `ip_ti_tco_1_is_ivvt__n__maf` | table | `0x7D654` | `0xD654` | 6 × 6 | u16 le | `0.0053333333*X` | X: `ldpm_maf_3`, Y: `ldpm_n_2` | Injection time used during idle. Cold engine  ✓ |
| `ip_ti_tco_1_pl_ivvt_1__n__maf` | table | `0x7D69C` | `0xD69C` | 16 × 12 | u16 le | `0.0053333333*X` | X: `ldpm_maf_8`, Y: `ldpm_n_11` | Injection time used for bank 1 during part load. Cold engine  ✓ |
| `ip_ti_tco_1_pl_ivvt_2__n__maf` | table | `0x7D81C` | `0xD81C` | 16 × 12 | u16 le | `0.0053333333*X` | X: `ldpm_maf_8`, Y: `ldpm_n_11` | Injection time used for bank 2 during part load. Cold engine  ✓ |
| `ip_ti_tco_2_is_ivvt__n__maf` | table | `0x7D99C` | `0xD99C` | 6 × 6 | u16 le | `0.0053333333*X` | X: `ldpm_maf_3`, Y: `ldpm_n_2` | Injection time used during idle. Warm engine  ✓ |
| `ip_ti_tco_2_pl_ivvt_1__n__maf` | table | `0x7D9E4` | `0xD9E4` | 16 × 12 | u16 le | `0.0053333333*X` | X: `ldpm_maf_8`, Y: `ldpm_n_11` | Injection time used for bank 1 during part load. Warm engine  ✓ |
| `ip_ti_tco_2_pl_ivvt_2__n__maf` | table | `0x7DB64` | `0xDB64` | 16 × 12 | u16 le | `0.0053333333*X` | X: `ldpm_maf_8`, Y: `ldpm_n_11` | Injection time used for bank 2 during part load. Warm engine  ✓ |
| `ip_tib__n__maf` | table | `0x7DCE4` | `0xDCE4` | 16 × 12 | u16 le | `0.0053333333*X` | X: `ldpm_maf_8`, Y: `ldpm_n_11` | Basic injection time  ✓ |
| `ip_tipr_cst__tco` | table | `0x7DE64` | `0xDE64` | 8 | u16 le | `0.0053333333*X` | Y: `ldpm_tco_3` | Pre injection time basic value  ✓ |
