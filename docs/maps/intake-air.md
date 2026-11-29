# Intake Air

17 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_maf_min_int_cdn_tia_plaus` | constant | `0x7077A` | `0x077A` | scalar | u16 le | `0.021194781*X` |  |   ✓ |
| `c_t_load_is_cdn_tia_plaus` | constant | `0x708C8` | `0x08C8` | scalar | u16 le | `0.49999237*X` |  |   ✓ |
| `c_t_vs_min_tia_plaus_diag` | constant | `0x70928` | `0x0928` | scalar | u16 le | `0.49999237*X` |  |   ✓ |
| `c_ctr_is_cdn_tia_plaus` | constant | `0x70B3C` | `0x0B3C` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_delta_tia` | constant | `0x70B47` | `0x0B47` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tco_diag` | constant | `0x70CDB` | `0x0CDB` | scalar | u8 le | `0.75*X-48.0` |  | Coolant temperature threshold for calculation of intake air temperature substitute values  ✓ |
| `c_tco_min_is_cdn_tia_plaus` | constant | `0x70D04` | `0x0D04` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_tia_dif_diag` | constant | `0x70D40` | `0x0D40` | scalar | u8 le | `0.75*X` |  |   ✓ |
| `c_tia_grd_max_diag` | constant | `0x70D41` | `0x0D41` | scalar | u8 le | `0.75*X` |  | Maximum intake air temperature change gradient  ✓ |
| `c_tia_max_diag` | constant | `0x70D43` | `0x0D43` | scalar | u8 le | `0.75*X-48.0` |  | Intake air temperature threshold for short to ground diagnosis  ✓ |
| `c_tia_min_diag` | constant | `0x70D45` | `0x0D45` | scalar | u8 le | `0.75*X-48.0` |  | Intake air temperature threshold for short to positive diagnosis  ✓ |
| `c_tia_plaus_dif_err` | constant | `0x70D4B` | `0x0D4B` | scalar | u8 le | `0.75*X` |  |   ✓ |
| `c_tia_sub_bol` | constant | `0x70D4E` | `0x0D4E` | scalar | u8 le | `0.75*X-48.0` |  | Intake air substitute temperature bottom limit  ✓ |
| `c_tia_sub_tol` | constant | `0x70D4F` | `0x0D4F` | scalar | u8 le | `0.75*X-48.0` |  | Intake air substitute temperature top limit  ✓ |
| `c_vs_max_is_cdn_tia_plaus` | constant | `0x70DDB` | `0x0DDB` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_vs_min_tia_plaus_diag` | constant | `0x70DE8` | `0x0DE8` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `id_t_is_min_tia_plaus_diag__tam` | table | `0x79466` | `0x9466` | 4 | u16 le | `0.49999237*X` | Y: `ldp_tam_tia_plaus_diag` |   ✓ |
