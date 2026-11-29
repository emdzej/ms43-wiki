# Airflow Meter

46 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_crlc_dly_ad_mmv` | constant | `0x700F0` | `0x00F0` | scalar | u16 le | `0.000015258789*X` |  |   ✓ |
| `c_crlc_maf_dly` | constant | `0x700FA` | `0x00FA` | scalar | u16 le | `0.000015258789*X` |  |   ✓ |
| `c_fac_hfm_max_diag` | constant | `0x70688` | `0x0688` | scalar | u16 le | `0.00390625*X` |  |   ✓ |
| `c_fac_hfm_min_diag` | constant | `0x7068A` | `0x068A` | scalar | u16 le | `0.00390625*X` |  |   ✓ |
| `c_maf_dyw_dly` | constant | `0x70732` | `0x0732` | scalar | u16 le | `0.021194781*X` |  |   ✓ |
| `c_maf_iga_hys` | constant | `0x70734` | `0x0734` | scalar | u16 le | `0.021195105*X` |  |   ✓ |
| `c_maf_iga_pas` | constant | `0x70736` | `0x0736` | scalar | u16 le | `0.021194781*X` |  |   ✓ |
| `c_maf_inc_hys` | constant | `0x70738` | `0x0738` | scalar | u16 le | `0.021194781*X` |  |   ✓ |
| `c_maf_kgh_diag_ini` | constant | `0x7075A` | `0x075A` | scalar | u16 le | `0.25*X` |  |   ✓ |
| `c_maf_max_diag` | constant | `0x70772` | `0x0772` | scalar | u16 le | `0.25*X` |  | Maximum load allowed by MAF diagnosis  ✓ |
| `c_maf_min_diag` | constant | `0x70776` | `0x0776` | scalar | u16 le | `0.25*X` |  |   ✓ |
| `c_crlc_maf_ivvt` | constant | `0x70B33` | `0x0B33` | scalar | u8 le | `0.00390625*X` |  |   ✓ |
| `c_maf_dyw` | constant | `0x70BC6` | `0x0BC6` | scalar | u8 le | `5.4470588*X` |  | MAF window for limited dynamics  ✓ |
| `c_maf_max_hfm_diag` | constant | `0x70BCE` | `0x0BCE` | scalar | u8 le | `5.4470588*X` |  |   ✓ |
| `c_maf_min_hfm_diag` | constant | `0x70BD2` | `0x0BD2` | scalar | u8 le | `5.4470588*X` |  |   ✓ |
| `c_maf_mmv_dif_crlc` | constant | `0x70BD5` | `0x0BD5` | scalar | u8 le | `0.00390625*X` |  | MAF moving mean value filtering factor  ✓ |
| `c_maf_mmv_hys` | constant | `0x70BD6` | `0x0BD6` | scalar | u8 le | `0.021278431*X` |  |   ✓ |
| `c_n_max_hfm_diag` | constant | `0x70BFC` | `0x0BFC` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_min_hfm_diag` | constant | `0x70C13` | `0x0C13` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_min_maf_diag` | constant | `0x70C17` | `0x0C17` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_sum_hfm_diag_max` | constant | `0x70C62` | `0x0C62` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_sum_hfm_max` | constant | `0x70C63` | `0x0C63` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_maf_sub_mmv_crlc_mon` | constant | `0x712CC` | `0x12CC` | scalar | u16 le | `0.000015259022*X` |  |   ✓ |
| `c_n_min_maf_diag_mon` | constant | `0x712F5` | `0x12F5` | scalar | u8 le | `32.0*X` |  | Minimum engine speed threshold for diagnosis of the MAF signal  ✓ |
| `id_crlc_maf_diag__n` | table | `0x758D2` | `0x58D2` | 4 | u8 le | `0.00390625*X` | Y: `ldp_n_32__crlc_maf_diag` |   ✓ |
| `id_maf_mon2__idx` | table | `0x75CC2` | `0x5CC2` | 10 | u8 le | `5.4470588*X` | Y: `ldpm_tst_rec_idx_mon2` | Monitoring of mass air flow  ✓ |
| `ip_crlc_maf_ivvt__n__maf_sub_diag` | table | `0x764AC` | `0x64AC` | 6 × 6 | u8 le | `0.00390625*X` | X: `ldp_maf_sub_diag__crlc_maf_ivvt`, Y: `ldp_n_32__crlc_maf_ivvt` | Correlation constant for filtering of maf_ivvt  ✓ |
| `ip_fac_maf_sub_ivvt__maf_sub_diag` | table | `0x76A84` | `0x6A84` | 6 | u8 le | `0.00390625*X` | Y: `ldp_maf_sub_diag__fac_maf_ivvt` |   ✓ |
| `ip_maf_2_diag__n` | table | `0x779CC` | `0x79CC` | 6 | u8 le | `5.4470588*X` | Y: `ldp_n_32__maf_2_diag` | MAF diagnosis. Used as a MAF substitute if there is a MAF and TPS error  ✓ |
| `ip_maf_add_tia_fac__tia` | table | `0x779D2` | `0x79D2` | 6 | u8 le | `0.0078125*X` | Y: `ldpm_tia_1` |   ✓ |
| `ip_maf_ign_crlc__n__maf_mes` | table | `0x779D8` | `0x79D8` | 6 × 6 | u8 le | `0.00390625*X` | X: `ldp_maf_mes__maf_ign_crlc`, Y: `ldp_n_32__maf_ign_crlc` | MAF signal filtering constant for maf_ign  ✓ |
| `ip_maf_tco_cor__tco` | table | `0x77AE6` | `0x7AE6` | 8 | u8 le | `0.0078125*X` | Y: `ldpm_tco_10` | Coolant temperature correction factor for maf_ti signal filtering  ✓ |
| `ip_maf_1_diag__n__tps_av` | table | `0x7AAEE` | `0xAAEE` | 16 × 16 | u16 le | `0.021194781*X` | X: `ldp_tps_av__maf_1_diag`, Y: `ldpm_n_32_6` | MAF diagnosis. Used as a MAF substitute if there is a MAF error  ✓ |
| `ip_maf_dly_ad_max__n` | table | `0x7ACFA` | `0xACFA` | 6 | u16 le | `0.021194781*X` | Y: `ldpm_n_32_21` |   ✓ |
| `ip_maf_dly_ad_min__n` | table | `0x7AD06` | `0xAD06` | 6 | u16 le | `0.021194781*X` | Y: `ldpm_n_32_21` |   ✓ |
| `ip_maf_vo_1__map__n` | table | `0x7AD76` | `0xAD76` | 8 × 12 | u16 le | `0.021194781*X` | X: `ldpm_n_32_10`, Y: `ldpm_map_1` | Valve overlap based MAF signal filtering for maf_ti  ✓ |
| `ip_maf_vo_2__map__n` | table | `0x7AE36` | `0xAE36` | 8 × 12 | u16 le | `0.021194781*X` | X: `ldpm_n_32_10`, Y: `ldpm_map_1` | Valve overlap based MAF signal filtering for maf_ti  ptr |
| `ip_maf_vo_3__map__n` | table | `0x7AEF6` | `0xAEF6` | 8 × 12 | u16 le | `0.021194781*X` | X: `ldpm_n_32_10`, Y: `ldpm_map_1` | Valve overlap based MAF signal filtering for maf_ti  ptr |
| `ip_maf_vo_4__map__n` | table | `0x7AFB6` | `0xAFB6` | 8 × 12 | u16 le | `0.021194781*X` | X: `ldpm_n_32_10`, Y: `ldpm_map_1` | Valve overlap based MAF signal filtering for maf_ti  ptr |
| `ip_maf_vo_5__map__n` | table | `0x7B076` | `0xB076` | 8 × 12 | u16 le | `0.021194781*X` | X: `ldpm_n_32_10`, Y: `ldpm_map_1` | Valve overlap based MAF signal filtering for maf_ti  ptr |
| `ip_maf_vo_6__map__n` | table | `0x7B136` | `0xB136` | 8 × 12 | u16 le | `0.021194781*X` | X: `ldpm_n_32_10`, Y: `ldpm_map_1` | Valve overlap based MAF signal filtering for maf_ti  ptr |
| `ip_maf_vo_7__map__n` | table | `0x7B1F6` | `0xB1F6` | 8 × 12 | u16 le | `0.021194781*X` | X: `ldpm_n_32_10`, Y: `ldpm_map_1` | Valve overlap based MAF signal filtering for maf_ti  ptr |
| `ip_maf_vo_8__map__n` | table | `0x7B2B6` | `0xB2B6` | 8 × 12 | u16 le | `0.021194781*X` | X: `ldpm_n_32_10`, Y: `ldpm_map_1` | Valve overlap based MAF signal filtering for maf_ti  ptr |
| `ip_nr_ip_maf__vo` | table | `0x7B690` | `0xB690` | 8 | u16 le | `0.00390625*X` | Y: `ldp_vo__nr_ip_maf` | Active _vo_ table for maf_ti signal filtering  ✓ |
| `ip_maf_sub_mmv_thd_mon` | table | `0x7ECB2` | `0xECB2` | 2 | u8 le | `5.4470588*X` | Y: `ldp_maf_sub__maf_sub_mmv_thd_mon` |   ✓ |
| `ip_maf_sub_mon` | table | `0x7ECB4` | `0xECB4` | 8 × 8 | u8 le | `5.4470588*X` | X: `ldp_tps_av_mon__maf_sub_mon`, Y: `ldp_n_32_mon__maf_sub_mon` | MAF substitute for signal monitoring  ✓ |
