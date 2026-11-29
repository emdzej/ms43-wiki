# Trailing Throttle Fuel Cut

44 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_cycnr_hys_puc` | constant | `0x70122` | `0x0122` | scalar | u16 le | `1.0*X` |  | Cycle counter to reset the trailing throttle fuel cut engine speed hysteresis  ✓ |
| `c_cycnr_hys_puc_st` | constant | `0x70124` | `0x0124` | scalar | u16 le | `1.0*X` |  | Cycle counter to reset the trailing throttle fuel cut engine speed hysteresis in cold condition  ✓ |
| `c_gr_max_slow_pu_at` | constant | `0x7069E` | `0x069E` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_gr_max_slow_pu_mt` | constant | `0x706A0` | `0x06A0` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_maf_int_dly_puc_max` | constant | `0x70740` | `0x0740` | scalar | u16 le | `0.027777829*X` |  | Limit value for the rest of the air mass flow for deactivation  ✓ |
| `c_n_vs_cru_gear2_puc_sp` | constant | `0x707C4` | `0x07C4` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_t_dly_fsd_pu` | constant | `0x70882` | `0x0882` | scalar | u16 le | `0.01*X` |  |   ✓ |
| `c_t_iga_lgrd_puc_msr` | constant | `0x708C2` | `0x08C2` | scalar | u16 le | `0.00017066667*X` |  |   ✓ |
| `c_t_puc_deacc_vs` | constant | `0x708F2` | `0x08F2` | scalar | u16 le | `0.00017066667*X` |  | Delay before activating trailing throttle fuel cut when stationary  ✓ |
| `c_cast_puc_cycnr_st_ast` | constant | `0x70B0D` | `0x0B0D` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_maf_dif_min_pu` | constant | `0x70BC5` | `0x0BC5` | scalar | u8 le | `5.4470588*X` |  |   ✓ |
| `c_n_hys_max_puc` | constant | `0x70BE8` | `0x0BE8` | scalar | u8 le | `32.0*X` |  | Engine speed hysteresis set entering trailing throttle fuel cut  ✓ |
| `c_n_hys_max_puc_dri` | constant | `0x70BE9` | `0x0BE9` | scalar | u8 le | `32.0*X` |  | Engine speed hysteresis set entering trailing throttle fuel cut. Drive engaged  ✓ |
| `c_n_hys_puc_st` | constant | `0x70BEA` | `0x0BEA` | scalar | u8 le | `32.0*X` |  | Engine speed hysteresis set entering trailing throttle fuel cut in cold condition  ✓ |
| `c_n_min_lgrd_pu` | constant | `0x70C16` | `0x0C16` | scalar | u8 le | `32.0*X` |  | Engine speed threshold to detect fast deceleration  ✓ |
| `c_n_min_puc_diag` | constant | `0x70C18` | `0x0C18` | scalar | u8 le | `32.0*X` |  | Engine speed threshold for trailing throttle fuel cut off limp home  ✓ |
| `c_n_min_slow_pu` | constant | `0x70C19` | `0x0C19` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_pvs_grd_pu` | constant | `0x70C48` | `0x0C48` | scalar | u8 le | `11.717647*X` |  |   ✓ |
| `c_t_lam_pu` | constant | `0x70C9D` | `0x0C9D` | scalar | u8 le | `0.096456693*X+0.90354331` |  |   ✓ |
| `c_t_min_puc_dly` | constant | `0x70CAC` | `0x0CAC` | scalar | u8 le | `0.0099999998*X` |  |   ✓ |
| `c_t_puc_dly_min` | constant | `0x70CB6` | `0x0CB6` | scalar | u8 le | `0.1*X` |  |   ✓ |
| `c_t_tco_sub_puc` | constant | `0x70CC7` | `0x0CC7` | scalar | u8 le | `10.0*X` |  |   ✓ |
| `c_tco_dly_puc_min` | constant | `0x70CDF` | `0x0CDF` | scalar | u8 le | `0.75*X-48.0` |  | Minimum coolant temperature for trailing throttle fuel cut activation  ✓ |
| `c_tco_min_pu` | constant | `0x70D06` | `0x0D06` | scalar | u8 le | `0.75*X-48.0` |  | Coolant temperature threshold to detect fast deceleration  ✓ |
| `c_tco_min_puc_st` | constant | `0x70D07` | `0x0D07` | scalar | u8 le | `0.75*X-48.0` |  | Coolant temperature to select the trailing throttle fuel cut engine speed hysteresis  ✓ |
| `c_tco_min_slow_pu` | constant | `0x70D08` | `0x0D08` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_vs_min_slow_pu` | constant | `0x70DE7` | `0x0DE7` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `id_deacc_n__n` | table | `0x758EA` | `0x58EA` | 4 | u8 le | `1.0*X` | Y: `ldp_n_32__deacc_n` |   ✓ |
| `id_n_hys_min_puc__vs__gear` | table | `0x75CFC` | `0x5CFC` | 4 × 6 | u8 le | `32.0*X` | X: `ldpm_gear_2`, Y: `ldpm_vs_2` | Engine speed hysteresis for trailing throttle fuel cut  ✓ |
| `id_n_hys_min_puc_dri__vs__gear` | table | `0x75D14` | `0x5D14` | 4 × 6 | u8 le | `32.0*X` | X: `ldpm_gear_2`, Y: `ldpm_vs_2` | Engine speed hysteresis for trailing throttle fuel cut. Drive engaged  ✓ |
| `id_t_slow_pu_iga__n` | table | `0x75E63` | `0x5E63` | 6 | u8 le | `0.1*X` | Y: `ldpm_n_32_45` |   ✓ |
| `id_t_slow_pu_isa__n` | table | `0x75E69` | `0x5E69` | 6 | u8 le | `0.1*X` | Y: `ldpm_n_32_45` |   ✓ |
| `ip_maf_mmv_pu__n` | table | `0x77AE0` | `0x7AE0` | 6 | u8 le | `5.4470588*X` | Y: `ldp_n_32__maf_mmv_pu` |   ✓ |
| `ip_n_min_accin_puc__tco` | table | `0x77C9B` | `0x7C9B` | 6 | u8 le | `32.0*X` | Y: `ldpm_tco_4` | Minimum engine speed for trailing throttle fuel cut. AC on  ✓ |
| `ip_n_min_puc__tco` | table | `0x77CA7` | `0x7CA7` | 6 | u8 le | `32.0*X` | Y: `ldpm_tco_4` | Minimum engine speed for trailing throttle fuel cut. AC off  ✓ |
| `id_t_tco_puc_deacc__tco` | table | `0x7948E` | `0x948E` | 4 | u16 le | `0.00017066406*X-5.59232` | Y: `ldp_tco__t_tco_puc_deacc` |   ✓ |
| `ip_maf_int_dly_puc_max__maf_int` | table | `0x7AD12` | `0xAD12` | 6 | u16 le | `0.027777829*X` | Y: `ldp_maf_int_puc__maf_int_dly_puc` | Initialisation value for the rest of the air mass flow for deactivation  ✓ |
| `ip_t_ch_puc_deacc__iga_cat` | table | `0x7BCAC` | `0xBCAC` | 4 | u16 le | `0.00017066406*X-5.59232` | Y: `ldp_iga_cat__t_ch_puc_deacc` |   ✓ |
| `ip_t_dly_puc__maf_kgh` | table | `0x7BDB4` | `0xBDB4` | 8 | u16 le | `0.000078120613*X-1.2799` | Y: `ldpm_maf_kgh_6` | Basic LAM-P-jump delay time of the catalyst purge function  ✓ |
| `ip_t_puc_deacc_1__n__maf_mmv` | table | `0x7C400` | `0xC400` | 6 × 4 | u16 le | `0.00017066667*X` | X: `ldp_maf_mmv__t_puc_deacc_1`, Y: `ldpm_n_8` | Delay before activating trailing throttle fuel cut. First gear  ✓ |
| `ip_t_puc_deacc_2__n__maf_mmv` | table | `0x7C430` | `0xC430` | 6 × 4 | u16 le | `0.00017066667*X` | X: `ldp_maf_mmv__t_puc_deacc_2`, Y: `ldpm_n_8` | Delay before activating trailing throttle fuel cut. Second gear  ✓ |
| `ip_t_puc_deacc_3__n__maf_mmv` | table | `0x7C460` | `0xC460` | 6 × 4 | u16 le | `0.00017066667*X` | X: `ldp_maf_mmv__t_puc_deacc_3`, Y: `ldpm_n_8` | Delay before activating trailing throttle fuel cut. Third gear  ✓ |
| `ip_t_puc_deacc_4__n__maf_mmv` | table | `0x7C490` | `0xC490` | 6 × 4 | u16 le | `0.00017066667*X` | X: `ldp_maf_mmv__t_puc_deacc_4`, Y: `ldpm_n_8` | Delay before activating trailing throttle fuel cut. Forth gear  ✓ |
| `ip_t_puc_deacc_5__n__maf_mmv` | table | `0x7C4C0` | `0xC4C0` | 6 × 4 | u16 le | `0.00017066667*X` | X: `ldp_maf_mmv__t_puc_deacc_5`, Y: `ldpm_n_8` | Delay before activating trailing throttle fuel cut. Fifth gear  ✓ |
