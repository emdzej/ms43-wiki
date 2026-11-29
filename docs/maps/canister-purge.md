# Canister Purge

30 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `t_cppwm_as` | constant | `0x70094` | `0x0094` | scalar | s8 le | `0.39062745*X+0.00031372549` |  | Canister purge valve duty cycle offset  ✓ |
| `c_cppwm_diagcps_maf` | constant | `0x700D8` | `0x00D8` | scalar | u16 le | `0.024414063*X` |  |   ✓ |
| `c_cppwm_diagcps_n` | constant | `0x700DA` | `0x00DA` | scalar | u16 le | `0.024414063*X` |  |   ✓ |
| `c_cppwm_max_ad` | constant | `0x700DC` | `0x00DC` | scalar | u16 le | `0.024414063*X` |  |   ✓ |
| `c_cppwm_max_cor_max` | constant | `0x700DE` | `0x00DE` | scalar | u16 le | `0.024414063*X` |  |   ✓ |
| `c_cppwm_max_is_diag` | constant | `0x700E0` | `0x00E0` | scalar | u16 le | `0.024414063*X` |  |   ✓ |
| `c_cppwm_min_ad` | constant | `0x700E2` | `0x00E2` | scalar | u16 le | `0.024414063*X` |  |   ✓ |
| `c_fac_amp_cp_is` | constant | `0x70682` | `0x0682` | scalar | u16 le | `0.000030518044*X` |  |   ✓ |
| `c_fac_ramp_slop` | constant | `0x7068C` | `0x068C` | scalar | u16 le | `0.000015258789*X` |  |   ✓ |
| `c_r_ls_open_min_diag` | constant | `0x70820` | `0x0820` | scalar | u16 le | `1.0*X` |  | "C_R_LS_OPEN_MIN_DIAG"  ✓ |
| `c_t_cp_1` | constant | `0x70850` | `0x0850` | scalar | u16 le | `0.1*X00` |  |   ✓ |
| `c_t_cp_2` | constant | `0x70852` | `0x0852` | scalar | u16 le | `0.1*X0000` |  |   ✓ |
| `c_t_cp_3` | constant | `0x70854` | `0x0854` | scalar | u16 le | `0.1*X000` |  |   ✓ |
| `c_t_cp_3_cat_var` | constant | `0x70856` | `0x0856` | scalar | u16 le | `0.1*X000` |  |   ✓ |
| `c_fac_cp_cyl_lam_ad_max` | constant | `0x70B58` | `0x0B58` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_fac_cp_min_fsd` | constant | `0x70B59` | `0x0B59` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_fac_inc_cor_cp` | constant | `0x70B6D` | `0x0B6D` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_lgrd_cppwm_neg_diagcps` | constant | `0x70BC1` | `0x0BC1` | scalar | u8 le | `0.024*X` |  |   ✓ |
| `c_lgrd_cppwm_pos_diagcps` | constant | `0x70BC2` | `0x0BC2` | scalar | u8 le | `0.024*X` |  |   ✓ |
| `c_p_sum_cp` | constant | `0x70C39` | `0x0C39` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_sum_cppwm_diagcps_max` | constant | `0x70C5A` | `0x0C5A` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_sum_t_cp_2` | constant | `0x70C6F` | `0x0C6F` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_tco_min_cp` | constant | `0x70CFA` | `0x0CFA` | scalar | u8 le | `0.75*X-48.0` |  | Coolant temperature threshold for activation conditions of STB_CP operation  ✓ |
| `ip_fac_ramp_cp__lamvdifcp__faccp` | table | `0x76B6C` | `0x6B6C` | 3 × 3 | u8 le | `0.062509802*X` | X: `ldp_fac_cp__fac_ramp_cp`, Y: `ldp_lam_mv_dif_cp__fac_ramp_cp` |   ✓ |
| `ip_cppwm_cps__cppwm` | table | `0x795A2` | `0x95A2` | 5 | u16 le | `0.024414063*X` | Y: `ldp_cppwm__cppwm_cps` | Evaporative emission control valve characteristic correction vs. CPPWM  ✓ |
| `ip_cppwm_max__n__maf` | table | `0x795AC` | `0x95AC` | 10 × 12 | u16 le | `0.024414063*X` | X: `ldpm_maf_1`, Y: `ldpm_n_32_7` | Evaporative emission control duty cycle in NORMAL operation  ✓ |
| `ip_cppwm_min__n__maf` | table | `0x7969C` | `0x969C` | 10 × 12 | u16 le | `0.024414063*X` | X: `ldpm_maf_1`, Y: `ldpm_n_32_7` | Evaporative emission control duty cycle in min operation  ✓ |
| `ip_cppwm_min_cat_var__n__maf` | table | `0x7978C` | `0x978C` | 10 × 12 | u16 le | `0.024414063*X` | X: `ldpm_maf_1`, Y: `ldpm_n_32_7` |   ptr |
| `ip_fac_dec_cp__maf_kgh` | table | `0x7A0B4` | `0xA0B4` | 8 | u16 le | `0.000015258789*X` | Y: `ldpm_maf_kgh_1` | Decrementation of the ramp slope for closing the evaporative emission control valve CPS  ✓ |
| `ip_fac_inc_cp__maf_kgh` | table | `0x7A0F0` | `0xA0F0` | 8 | u16 le | `0.000015258789*X` | Y: `ldpm_maf_kgh_1` | Incrementation of the ramp slope for opening the evaporative emission control valve CPS  ✓ |
