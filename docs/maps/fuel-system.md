# Fuel System

26 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_ena_fco_diag` | constant | `0x70680` | `0x0680` | scalar | u16 le | `0.065535973*X` |  | Fuel tank level for enabling fuel consumption diagnosis  ✓ |
| `c_ftl_diag_max` | constant | `0x7069C` | `0x069C` | scalar | u16 le | `0.065522621*X` |  | Maximum fuel tank level for fuel tank level diagnosis  ✓ |
| `c_maf_min_fsd` | constant | `0x70778` | `0x0778` | scalar | u16 le | `0.021194781*X` |  | Minimum load for fuel tank level diagnosis  ✓ |
| `c_t_dly_reac_fsd` | constant | `0x70892` | `0x0892` | scalar | u16 le | `0.01*X` |  |   ✓ |
| `c_t_dly_reac_fsd_maf` | constant | `0x70894` | `0x0894` | scalar | u16 le | `0.01*X` |  |   ✓ |
| `c_t_dly_stop_refu` | constant | `0x70898` | `0x0898` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_t_maf_min_fsd` | constant | `0x708CA` | `0x08CA` | scalar | u16 le | `0.01*X` |  |   ✓ |
| `c_t_sum_max_max_fsd` | constant | `0x70904` | `0x0904` | scalar | u16 le | `0.019999999*X` |  |   ✓ |
| `c_t_sum_min_fsd_ld` | constant | `0x70906` | `0x0906` | scalar | u16 le | `0.019999999*X` |  |   ✓ |
| `c_t_sum_min_max_fsd` | constant | `0x70908` | `0x0908` | scalar | u16 le | `0.019999999*X` |  |   ✓ |
| `c_t_sum_rst_max_fsd` | constant | `0x7090A` | `0x090A` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_ctr_ftl_not_vld` | constant | `0x70B3B` | `0x0B3B` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_maf_min_ti_ad_fsd` | constant | `0x70BD4` | `0x0BD4` | scalar | u8 le | `5.4470588*X` |  |   ✓ |
| `c_stop_max_fsd` | constant | `0x70C56` | `0x0C56` | scalar | u8 le | `1.0*X` |  | Maximum value for the debounce counter ctr_stop_fsd  ✓ |
| `c_t_fuc_diag` | constant | `0x70C98` | `0x0C98` | scalar | u8 le | `0.1*X` |  |   ✓ |
| `c_tco_min_fsd_pu` | constant | `0x70CFF` | `0x0CFF` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_v_fuc_h` | constant | `0x70D6C` | `0x0D6C` | scalar | u8 le | `0.01953125*X` |  | Fuel filler cap switch voltage high  ✓ |
| `c_v_fuc_l` | constant | `0x70D6D` | `0x0D6D` | scalar | u8 le | `0.01953125*X` |  | Fuel filler cap switch voltage low  ✓ |
| `c_vs_ftl_diag_max` | constant | `0x70DC6` | `0x0DC6` | scalar | u8 le | `1.0*X` |  | Maximum vehicle speed for fuel tank level diagnosis  ✓ |
| `c_fco_diag_max` | constant | `0x70E28` | `0x0E28` | scalar | s8 le | `1.0*X` |  | Maximum fuel tank level for fuel consumption diagnosis  ✓ |
| `c_fco_diag_min` | constant | `0x70E29` | `0x0E29` | scalar | s8 le | `1.0*X` |  | Minimum fuel tank level for fuel consumption diagnosis  ✓ |
| `c_ftl_dec_ftl_diag_min` | constant | `0x70E2A` | `0x0E2A` | scalar | s8 le | `1.0*X` |  | Minimum fuel tank level for decreasing fuel tank level diagnosis  ✓ |
| `c_ftl_diag_min` | constant | `0x70E2B` | `0x0E2B` | scalar | s8 le | `1.0*X` |  | Minimum fuel tank level for fuel tank level diagnosis  ✓ |
| `c_tam_min_fsd` | constant | `0x70E37` | `0x0E37` | scalar | s8 le | `1.0*X` |  | Minimum ambient temperature threshold for fuel system diagnosis  ✓ |
| `id_stop_dec_fsd__toil_max` | table | `0x75E1F` | `0x5E1F` | 4 | u8 le | `1.0*X` | Y: `ldp_toil_max__stop_dec_fsd` | Decrement value for the debounce counter ctr_stop_fsd  ✓ |
| `id_stop_inc_fsd__tco_st` | table | `0x75E23` | `0x5E23` | 4 | u8 le | `1.0*X` | Y: `ldp_tco_st` | Increment value for the debounce counter ctr_stop_fsd  ✓ |
