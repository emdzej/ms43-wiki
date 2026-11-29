# Intake Model

6 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `ip_map_ini_ast__tco` | table | `0x7B38E` | `0xB38E` | 4 | u16 le | `0.082921489*X` | Y: `ldp_tco__map_ini_ast` | Calculated manifold air pressure intialization value after engine start  ✓ |
| `ip_vol_im__n__maf_mes` | table | `0x7E9F4` | `0xE9F4` | 8 × 6 | u16 le | `0.0093476789*X+0.99065232` | X: `ldpm_maf_mes_1`, Y: `ldpm_n_32_13` | Effective intake manifold volume at increasing load during part load and full load  ✓ |
| `ip_vol_im_is__n__maf_mes` | table | `0x7EA54` | `0xEA54` | 8 × 6 | u16 le | `0.0093476789*X+0.99065232` | X: `ldpm_maf_mes_2`, Y: `ldpm_n_32_55` | Effective intake manifold volume at increasing load during idle, trailing throttle and trailing throttle fuel cut-off  ✓ |
| `ip_vol_im_neg__n__maf_mes` | table | `0x7EAB4` | `0xEAB4` | 8 × 6 | u16 le | `0.0093476789*X+0.99065232` | X: `ldpm_maf_mes_1`, Y: `ldpm_n_32_13` | Effective intake manifold volume at decreasing load during part load and full load  ✓ |
| `ip_vol_im_neg_is__n__maf_mes` | table | `0x7EB14` | `0xEB14` | 8 × 6 | u16 le | `0.0093476789*X+0.99065232` | X: `ldpm_maf_mes_2`, Y: `ldpm_n_32_55` | Effective intake manifold volume at decreasing load during idle, trailing throttle and trailing throttle fuel cut-off  ✓ |
| `id_map_grd_iga_tra__n` | table | `0x7EB84` | `0xEB84` | 4 | s16 le | `0.16584171*X+0.041460356` | Y: `ldpm_n_32_16` |   ✓ |
