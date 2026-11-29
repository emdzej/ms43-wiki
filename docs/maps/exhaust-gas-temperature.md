# Exhaust Gas Temperature

18 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_dew_wall` | constant | `0x70128` | `0x0128` | scalar | u16 le | `0.015609741*X-33.0` |  |   ✓ |
| `c_teg_mes_grd_max` | constant | `0x70932` | `0x0932` | scalar | u16 le | `0.015625*X` |  |   ✓ |
| `c_fac_crlc_dec_puc_down_1` | constant | `0x70B5C` | `0x0B5C` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_fac_crlc_dec_puc_down_2` | constant | `0x70B5D` | `0x0B5D` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_fac_crlc_wall_dec_puc_down_1` | constant | `0x70B62` | `0x0B62` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_fac_crlc_wall_dec_puc_down_2` | constant | `0x70B63` | `0x0B63` | scalar | u8 le | `0.0078125*X` |  |   ✓ |
| `c_toil_temp_sub_ex_dif_min` | constant | `0x70D5E` | `0x0D5E` | scalar | u8 le | `0.79607843*X-48.0` |  |   ✓ |
| `c_toil_temp_sub_level_min` | constant | `0x70D5F` | `0x0D5F` | scalar | u8 le | `0.79607843*X-48.0` |  |   ✓ |
| `ip_crlc_dew_wall_down__maf_kgh` | table | `0x76498` | `0x6498` | 6 | u8 le | `0.00390625*X` | Y: `ldpm_maf_kgh_18` |   ✓ |
| `ip_crlc_dew_wall_up__maf_kgh` | table | `0x7649E` | `0x649E` | 6 | u8 le | `0.00390625*X` | Y: `ldpm_maf_kgh_18` |   ✓ |
| `ip_crlc_fac_toil__tempsptoildif` | table | `0x764A4` | `0x64A4` | 8 | u8 le | `0.03125*X` | Y: `ldpm_temp_sp_toil_dif_1` |   ✓ |
| `ip_crlc_wall_fac_toil__tmptoildi` | table | `0x764D8` | `0x64D8` | 8 | u8 le | `0.03125*X` | Y: `ldpm_temp_sp_toil_dif_1` |   ✓ |
| `ip_crlc_dec_puc_up_1__maf_int_pu` | table | `0x7997C` | `0x997C` | 8 | u16 le | `0.000015258789*X` | Y: `ldpm_maf_int_puc_temp_sub_1` |   ✓ |
| `ip_crlc_dec_puc_up_2__maf_int_pu` | table | `0x7999C` | `0x999C` | 8 | u16 le | `0.000015258789*X` | Y: `ldpm_maf_int_puc_temp_sub_1` |   ✓ |
| `ip_crlc_wall_dec_puc_up_1__maf_i` | table | `0x79BD8` | `0x9BD8` | 8 | u16 le | `0.000015258789*X` | Y: `ldpm_maf_int_puc_temp_sub_1` |   ✓ |
| `ip_crlc_wall_dec_puc_up_2__maf_i` | table | `0x79BF8` | `0x9BF8` | 8 | u16 le | `0.000015258789*X` | Y: `ldpm_maf_int_puc_temp_sub_1` |   ✓ |
| `ip_egy_dew_end_st_down__tco_st__temp_mmv_sub_wall_down` | table | `0x79F80` | `0x9F80` | 8 × 8 | u16 le | `0.11377777*X` | X: `ldp_temp_mmv_sub_wall_down_1__eg`, Y: `ldpm_tco_st_9` | Post-catalyst amount of heat depending on start temperature and manifold wall temperature  ✓ |
| `ip_egy_dew_end_st_up__tco_st__temp_mmv_sub_wall_up` | table | `0x7A000` | `0xA000` | 8 × 8 | u16 le | `0.11377777*X` | X: `ldp_temp_mmv_sub_wall_up_1__egy_`, Y: `ldpm_tco_st_9` | Pre-catalyst amount of heat depending on start temperature and manifold wall temperature  ✓ |
