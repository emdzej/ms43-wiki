# Misfire

74 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_sum_a_ftp_min` | constant | `0x700AA` | `0x00AA` | scalar | u16 le | `0.33333333*X` |  |   ✓ |
| `c_accout_dly_er` | constant | `0x700BA` | `0x00BA` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  |   ✓ |
| `c_amt_gs_dly_er` | constant | `0x700CC` | `0x00CC` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  |   ✓ |
| `c_crk_dif_max_er` | constant | `0x700E4` | `0x00E4` | scalar | u16 le | `0.01528865*X` |  |   ✓ |
| `c_dif_max_t_seg_ad_er` | constant | `0x7012A` | `0x012A` | scalar | u16 le | `0.01528865*X` |  |   ✓ |
| `c_dly_er_rr` | constant | `0x7012E` | `0x012E` | scalar | u16 le | `10.0*X` |  |   ✓ |
| `c_dyn_max_t_seg_ad_er` | constant | `0x7067E` | `0x067E` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_maf_dif_dly_er` | constant | `0x7072C` | `0x072C` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  |   ✓ |
| `c_map_grd_dly_er` | constant | `0x70782` | `0x0782` | scalar | u16 le | `0.0099999996*X+0.00000000037247841` |  |   ✓ |
| `c_mis_a_min_nr` | constant | `0x70784` | `0x0784` | scalar | u16 le | `1.0*X` |  | Cylinder identification ratio for CARB A criteria detection  ✓ |
| `c_mis_a_thd` | constant | `0x70786` | `0x0786` | scalar | u16 le | `1.0*X` |  | Threshold used for cylinder shut off during CARB A criteria window  ✓ |
| `c_mis_b_min_nr` | constant | `0x70788` | `0x0788` | scalar | u16 le | `1.0*X` |  | Cylinder indentification ratio for CARB B criteria detection  ✓ |
| `c_n_max_er` | constant | `0x707AA` | `0x07AA` | scalar | u16 le | `1.0*X` |  | Maximum engine speed for misfire detection  ✓ |
| `c_n_min_er` | constant | `0x707B4` | `0x07B4` | scalar | u16 le | `1.0*X` |  | Minimum engine speed for misfire detection  ✓ |
| `c_t_mis_min_puc` | constant | `0x708EE` | `0x08EE` | scalar | u16 le | `100.0*X` |  |   ✓ |
| `c_t_seg_ad_crlc_er` | constant | `0x70900` | `0x0900` | scalar | u16 le | `0.000015258789*X` |  |   ✓ |
| `c_t_seg_ad_crlc_er_raw` | constant | `0x70902` | `0x0902` | scalar | u16 le | `0.000015258789*X` |  |   ✓ |
| `schw_auss_b1` | constant | `0x70A34` | `0x0A34` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `schw_auss_b4` | constant | `0x70A36` | `0x0A36` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_crlc_is_er_diag` | constant | `0x70B31` | `0x0B31` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_cycnr_supp_dyn_dly_er` | constant | `0x70B44` | `0x0B44` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_mis_max_nr_off_iv` | constant | `0x70BDA` | `0x0BDA` | scalar | u8 le | `1.0*X` |  | Maximum number of allowed cylinder to be shut off after detection of the misfire status CARB A  ✓ |
| `c_mis_min_nr_puc` | constant | `0x70BDB` | `0x0BDB` | scalar | u8 le | `1.0*X+1.0` |  | Minimum number of trailing throttle fuel cut-off phases before cancelling cylinder(s) shut-off  ✓ |
| `c_mis_nr_off_iv_igcfb` | constant | `0x70BDC` | `0x0BDC` | scalar | u8 le | `1.0*X` |  | Maximum number of cylinders that can be shut off due to misfire  ✓ |
| `c_n_max_t_seg_ad_er` | constant | `0x70C0B` | `0x0C0B` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_min_t_seg_ad_er` | constant | `0x70C1A` | `0x0C1A` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_maf_ftl_max` | constant | `0x70E09` | `0x0E09` | scalar | u8 le | `5.4470588*X` |  |   ✓ |
| `id_mis_a_obd_cat__temp_sub_cat` | table | `0x75CCC` | `0x5CCC` | 6 | u8 le | `1.0*X` | Y: `ldp_temp_sub_cat__mis_a_obd` |   ✓ |
| `ip_cycnr_dly_st_er__tco_st` | table | `0x76527` | `0x6527` | 8 | u8 le | `1.0*X` | Y: `ldp_tco_st__cycnr_dly_st_er` |   ✓ |
| `ip_fac_er__n__maf` | table | `0x767AA` | `0x67AA` | 6 × 6 | u8 le | `0.0099999998*X` | X: `ldp_maf__fac_er`, Y: `ldp_n_32__fac_er` |   ✓ |
| `ip_fac_thd_er_ch_2__iga_ch_2` | table | `0x76C0B` | `0x6C0B` | 4 | u8 le | `0.0078125*X` | Y: `ldp_iga_ch_2__fac_thd_er_ch_2` |   ✓ |
| `ip_fac_thd_er_ch_3__iga_ch_3` | table | `0x76C0F` | `0x6C0F` | 4 | u8 le | `0.0078125*X` | Y: `ldp_iga_ch_3__fac_thd_er_ch_3` |   ✓ |
| `ip_fac_thd_er_is__iga_mv_12` | table | `0x76C13` | `0x6C13` | 6 | u8 le | `0.0078125*X` | Y: `ldp_iga_mv_12__fac_thd_er_is` |   ✓ |
| `ip_fac_thd_er_is_diag__tco` | table | `0x76C19` | `0x6C19` | 8 | u8 le | `0.0078110235*X+0.00018899654` | Y: `ldp_tco__tco_fac_thd_is_er_diag` |   ✓ |
| `ip_maf_min_er__n_32` | table | `0x77A9A` | `0x7A9A` | 6 | u8 le | `5.4470588*X` | Y: `ldp_n_32__maf_min_er` |   ✓ |
| `ip_mis_a_fac__n__maf` | table | `0x77AFA` | `0x7AFA` | 6 × 6 | u8 le | `1.0*X` | X: `ldp_maf__mis_a_fac`, Y: `ldp_n_32__mis_a_fac` |   ✓ |
| `ip_crlc_drv2_at_er__n_32` | table | `0x79AC8` | `0x9AC8` | 4 | u16 le | `0.000015258789*X` | Y: `ldpm_n_32_43` |   ✓ |
| `ip_crlc_drv2_mt_er__n_32` | table | `0x79AD0` | `0x9AD0` | 4 | u16 le | `0.000015258789*X` | Y: `ldpm_n_32_44` |   ✓ |
| `ip_fac_drv2_at_er__n_32` | table | `0x7A0D0` | `0xA0D0` | 4 | u16 le | `0.0039061584*X` | Y: `ldpm_n_32_43` |   ✓ |
| `ip_fac_drv2_mt_er__n_32` | table | `0x7A0D8` | `0xA0D8` | 4 | u16 le | `0.0039061584*X` | Y: `ldpm_n_32_44` |   ✓ |
| `ip_fac_thd_er__tco` | table | `0x7A294` | `0xA294` | 8 | u16 le | `0.0039062743*X-0.0000062243137` | Y: `ldp_tco__thd_er` |   ✓ |
| `ip_maf_dif_max_er__maf` | table | `0x7ACEE` | `0xACEE` | 6 | u16 le | `0.021194781*X` | Y: `ldp_maf__maf_dif_max_er` |   ✓ |
| `ip_map_grd_max_pos_er__map` | table | `0x7B376` | `0xB376` | 6 | u16 le | `0.16584298*X` | Y: `ldp_map__map_grd_max_pos_er` |   ✓ |
| `ip_map_grd_min_neg_er__map` | table | `0x7B382` | `0xB382` | 6 | u16 le | `0.16584045*X-10868.52` | Y: `ldp_map__map_grd_min_neg_er` |   ✓ |
| `ip_mis_fac_thd_iv_er__n_32` | table | `0x7B396` | `0xB396` | 6 | u16 le | `0.000015258789*X` | Y: `ldp_n_32__mis_fac_thd_iv_er` |   ✓ |
| `ip_n_min_dif_er__tco__cycnr` | table | `0x7B554` | `0xB554` | 8 × 8 | u16 le | `1.0*X` | X: `ldp_cycnr__n_min_dif_er`, Y: `ldp_tco__n_min_dif_er` |   ✓ |
| `ip_thd_at_er__n_32__maf` | table | `0x7D184` | `0xD184` | 12 × 6 | u16 le | `-0.66663615*X-0.33336385` | X: `ldpm_maf_2`, Y: `ldp_n_32__thd_at_er` |   ✓ |
| `ip_thd_er_is__n__maf` | table | `0x7D214` | `0xD214` | 4 × 6 | u16 le | `-0.66663615*X-0.33336385` | X: `ldp_maf__thd_er_is`, Y: `ldp_n__thd_er_is` |   ✓ |
| `ip_thd_er_is_diag__n__maf` | table | `0x7D244` | `0xD244` | 4 × 4 | u16 le | `-0.66663615*X-0.33336385` | X: `ldp_maf__thd_er_is_diag`, Y: `ldp_n__thd_er_is_diag` |   ✓ |
| `ip_thd_mt_er__n_32__maf` | table | `0x7D264` | `0xD264` | 12 × 6 | u16 le | `-0.66663615*X-0.33336385` | X: `ldpm_maf_2`, Y: `ldp_n_32__thd_mt_er` |   ✓ |
| `ip_tors_0_at__n_32` | table | `0x7DE74` | `0xDE74` | 6 | u16 le | `0.0039062622*X` | Y: `ldpm_n_32_31` |   ✓ |
| `ip_tors_0_at_er__n_32__maf` | table | `0x7DE80` | `0xDE80` | 6 × 6 | u16 le | `0.66664632*X-21844.667` | X: `ldp_maf__tors_0_at_er`, Y: `ldpm_n_32_31` |   ✓ |
| `ip_tors_0_mt__n_32` | table | `0x7DEC8` | `0xDEC8` | 6 | u16 le | `0.0039062622*X` | Y: `ldpm_n_32_32` |   ✓ |
| `ip_tors_0_mt_er__n_32__maf` | table | `0x7DED4` | `0xDED4` | 6 × 6 | u16 le | `0.66664632*X-21844.667` | X: `ldp_maf__tors_0_mt_er`, Y: `ldpm_n_32_32` |   ✓ |
| `ip_tors_1_at__n_32` | table | `0x7DF1C` | `0xDF1C` | 6 | u16 le | `0.0039062622*X` | Y: `ldpm_n_32_33` |   ✓ |
| `ip_tors_1_at_er__n_32__maf` | table | `0x7DF28` | `0xDF28` | 6 × 6 | u16 le | `0.66664632*X-21844.667` | X: `ldp_maf__tors_1_at_er`, Y: `ldpm_n_32_33` |   ✓ |
| `ip_tors_1_mt__n_32` | table | `0x7DF70` | `0xDF70` | 6 | u16 le | `0.0039062622*X` | Y: `ldpm_n_32_34` |   ✓ |
| `ip_tors_1_mt_er__n_32__maf` | table | `0x7DF7C` | `0xDF7C` | 6 × 6 | u16 le | `0.66664632*X-21844.667` | X: `ldp_maf__tors_1_mt_er`, Y: `ldpm_n_32_34` |   ✓ |
| `ip_tors_2_at__n_32` | table | `0x7DFC4` | `0xDFC4` | 6 | u16 le | `0.0039062622*X` | Y: `ldpm_n_32_35` |   ✓ |
| `ip_tors_2_at_er__n_32__maf` | table | `0x7DFD0` | `0xDFD0` | 6 × 6 | u16 le | `0.66664632*X-21844.667` | X: `ldp_maf__tors_2_at_er`, Y: `ldpm_n_32_35` |   ✓ |
| `ip_tors_2_mt__n_32` | table | `0x7E018` | `0xE018` | 6 | u16 le | `0.0039062622*X` | Y: `ldpm_n_32_36` |   ✓ |
| `ip_tors_2_mt_er__n_32__maf` | table | `0x7E024` | `0xE024` | 6 × 6 | u16 le | `0.66664632*X-21844.667` | X: `ldp_maf__tors_2_mt_er`, Y: `ldpm_n_32_36` |   ✓ |
| `ip_tors_3_at__n_32` | table | `0x7E06C` | `0xE06C` | 6 | u16 le | `0.0039062622*X` | Y: `ldpm_n_32_37` |   ✓ |
| `ip_tors_3_at_er__n_32__maf` | table | `0x7E078` | `0xE078` | 6 × 6 | u16 le | `0.66664632*X-21844.667` | X: `ldp_maf__tors_3_at_er`, Y: `ldpm_n_32_37` |   ✓ |
| `ip_tors_3_mt__n_32` | table | `0x7E0C0` | `0xE0C0` | 6 | u16 le | `0.0039062622*X` | Y: `ldpm_n_32_38` |   ✓ |
| `ip_tors_3_mt_er__n_32__maf` | table | `0x7E0CC` | `0xE0CC` | 6 × 6 | u16 le | `0.66664632*X-21844.667` | X: `ldp_maf__tors_3_mt_er`, Y: `ldpm_n_32_38` |   ✓ |
| `ip_tors_4_at__n_32` | table | `0x7E114` | `0xE114` | 6 | u16 le | `0.0039062622*X` | Y: `ldpm_n_32_39` |   ✓ |
| `ip_tors_4_at_er__n_32__maf` | table | `0x7E120` | `0xE120` | 6 × 6 | u16 le | `0.66664632*X-21844.667` | X: `ldp_maf__tors_4_at_er`, Y: `ldpm_n_32_39` |   ✓ |
| `ip_tors_4_mt__n_32` | table | `0x7E168` | `0xE168` | 6 | u16 le | `0.0039062622*X` | Y: `ldpm_n_32_40` |   ✓ |
| `ip_tors_4_mt_er__n_32__maf` | table | `0x7E174` | `0xE174` | 6 × 6 | u16 le | `0.66664632*X-21844.667` | X: `ldp_maf__tors_4_mt_er`, Y: `ldpm_n_32_40` |   ✓ |
| `ip_tors_5_at__n_32` | table | `0x7E1BC` | `0xE1BC` | 6 | u16 le | `0.0039062622*X` | Y: `ldpm_n_32_41` |   ✓ |
| `ip_tors_5_at_er__n_32__maf` | table | `0x7E1C8` | `0xE1C8` | 6 × 6 | u16 le | `0.66664632*X-21844.667` | X: `ldp_maf__tors_5_at_er`, Y: `ldpm_n_32_41` |   ✓ |
| `ip_tors_5_mt__n_32` | table | `0x7E210` | `0xE210` | 6 | u16 le | `0.0039062622*X` | Y: `ldpm_n_32_42` |   ✓ |
| `ip_tors_5_mt_er__n_32__maf` | table | `0x7E21C` | `0xE21C` | 6 × 6 | u16 le | `0.66664632*X-21844.667` | X: `ldp_maf__tors_5_mt_er`, Y: `ldpm_n_32_42` |   ✓ |
