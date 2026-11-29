# Anti Jerk

22 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_maf_min_aj` | constant | `0x70774` | `0x0774` | scalar | u16 le | `0.021194781*X` |  |   ✓ |
| `c_n_max_aj` | constant | `0x70BEF` | `0x0BEF` | scalar | u8 le | `32.0*X` |  | Maximum engine speed threshold for application condition of anti-jerk function  ✓ |
| `c_n_min_aj` | constant | `0x70C0E` | `0x0C0E` | scalar | u8 le | `32.0*X` |  | Minimum engine speed threshold for application condition of anti-jerk function  ✓ |
| `c_n_thd_aj` | constant | `0x70C26` | `0x0C26` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_pvs_grd_min_aj` | constant | `0x70C45` | `0x0C45` | scalar | u8 le | `11.717647*X` |  |   ✓ |
| `c_pvs_grd_min_aj_amt` | constant | `0x70C46` | `0x0C46` | scalar | u8 le | `11.717647*X` |  |   ✓ |
| `c_pvs_grd_min_dri_aj` | constant | `0x70C47` | `0x0C47` | scalar | u8 le | `11.717647*X` |  |   ✓ |
| `c_sum_trig_aj` | constant | `0x70C70` | `0x0C70` | scalar | u8 le | `1.0*X` |  | Number of anti-jerk ignition angle intervention triggering  ✓ |
| `c_t_dly_aj` | constant | `0x70C88` | `0x0C88` | scalar | u8 le | `10.0*X` |  |   ✓ |
| `c_t_max_ip_aj` | constant | `0x70CA2` | `0x0CA2` | scalar | u8 le | `10.0*X` |  |   ✓ |
| `c_tco_min_aj` | constant | `0x70CF6` | `0x0CF6` | scalar | u8 le | `0.75*X-48.0` |  | Minimum coolant temperature threshold for application condition of anti-jerk function  ✓ |
| `c_vs_min_aj` | constant | `0x70DE0` | `0x0DE0` | scalar | u8 le | `1.0*X` |  | Minimum vehicle speed threshold for application condition of anti-jerk function  ✓ |
| `c_vs_min_aj_amt` | constant | `0x70DE1` | `0x0DE1` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `id_t_dly_iga_aj_at__gear` | table | `0x75E2D` | `0x5E2D` | 6 | u8 le | `10.0*X` | Y: `ldpm_gear_1` |   ✓ |
| `id_t_dly_iga_aj_mt__gear` | table | `0x75E33` | `0x5E33` | 6 | u8 le | `10.0*X` | Y: `ldpm_gear_1` |   ✓ |
| `id_t_iga_inc_aj_at__gear` | table | `0x75E39` | `0x5E39` | 6 | u8 le | `10.965333*X` | Y: `ldpm_gear_1` |   ✓ |
| `id_t_iga_inc_aj_mt__gear` | table | `0x75E3F` | `0x5E3F` | 6 | u8 le | `10.965333*X` | Y: `ldpm_gear_1` |   ✓ |
| `id_t_max_aj_at__gear` | table | `0x75E45` | `0x5E45` | 6 | u8 le | `10.0*X` | Y: `ldpm_gear_1` |   ✓ |
| `id_t_max_aj_mt__gear` | table | `0x75E4B` | `0x5E4B` | 6 | u8 le | `10.0*X` | Y: `ldpm_gear_1` |   ✓ |
| `ip_t_seg_grd_end_aj__n` | table | `0x7C73E` | `0xC73E` | 10 | u16 le | `0.0000038146944*X-0.125` | Y: `ldpm_n_3` |   ✓ |
| `ip_t_seg_grd_st_1_aj__n__maf` | table | `0x7C752` | `0xC752` | 10 × 3 | u16 le | `0.0000038146973*X-0.125` | X: `ldpm_maf_12`, Y: `ldpm_n_3` |   ✓ |
| `ip_t_seg_grd_st_2_aj__n__maf` | table | `0x7C78E` | `0xC78E` | 10 × 3 | u16 le | `0.0000038146973*X-0.125` | X: `ldpm_maf_12`, Y: `ldpm_n_3` |   ✓ |
