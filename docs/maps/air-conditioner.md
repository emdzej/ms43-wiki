# Air Conditioner

11 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_fac_t_accin_on` | constant | `0x70690` | `0x0690` | scalar | u16 le | `0.000015258789*X` |  |   ✓ |
| `c_accin_dly_1` | constant | `0x70AC8` | `0x0AC8` | scalar | u8 le | `0.1*X` |  | Time delay to deactivate air condition compressor during full load  ✓ |
| `c_accin_dly_1_lock_fl` | constant | `0x70AC9` | `0x0AC9` | scalar | u8 le | `1.0*X` |  | Time delay for renewed triggering of the air condition compressor deactivation at full load  ✓ |
| `c_accin_dly_4` | constant | `0x70ACA` | `0x0ACA` | scalar | u8 le | `0.1*X` |  | Time delay to deactivate air condition compressor after Start  ✓ |
| `c_accin_dly_5` | constant | `0x70ACB` | `0x0ACB` | scalar | u8 le | `0.1*X` |  | Time delay between two air condition activations  ✓ |
| `c_tco_max_accin` | constant | `0x70CEE` | `0x0CEE` | scalar | u8 le | `0.75*X-48.0` |  | Maximum coolant temperature threshold for air condition compressor activation  ✓ |
| `c_tco_max_accin_hys` | constant | `0x70CEF` | `0x0CEF` | scalar | u8 le | `0.75*X` |  | Hysteresis for maximum coolant temperature threshold for air condition compressor activation  ✓ |
| `c_vs_max_accin` | constant | `0x70DCE` | `0x0DCE` | scalar | u8 le | `1.0*X` |  | Maximum vehicle speed to deactivate the air condition compressor  ✓ |
| `ip_accin_dly_2__n` | table | `0x7953A` | `0x953A` | 3 | u16 le | `0.0099999996*X+0.00000000037247841` | Y: `ldpm_n_32_17` | Time delay to activate air condition compressor when LV_ACCIN = 1  ✓ |
| `ip_accin_dly_3__n` | table | `0x79540` | `0x9540` | 3 | u16 le | `0.0099999996*X+0.00000000037247841` | Y: `ldpm_n_32_17` | Time delay to deactivate air condition compressor when LV_ACCIN = 0  ✓ |
| `ip_fac_t_accin_inc__n` | table | `0x7A278` | `0xA278` | 4 | u16 le | `0.000015212506*X+0.00018478749` | Y: `ldp_n__fac_t_accin_inc` |   ✓ |
