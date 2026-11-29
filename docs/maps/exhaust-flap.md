# Exhaust Flap

17 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_pvs_hys_ef` | constant | `0x70C49` | `0x0C49` | scalar | u8 le | `0.46862745*X` |  | Pedal input hysteresis for exhaust flap activation  ✓ |
| `c_state_ch_2_ef` | constant | `0x70C4E` | `0x0C4E` | scalar | u8 le | `1.0*X` |  | Exhaust Flap state during catalyst heating 2 state  ✓ |
| `c_state_vs_min_ef_at` | constant | `0x70C54` | `0x0C54` | scalar | u8 le | `1.0*X` |  | Exhaust Flap state before minimum vehicle speed threshold is exceeded. Automatic transmission  ✓ |
| `c_state_vs_min_ef_mt` | constant | `0x70C55` | `0x0C55` | scalar | u8 le | `1.0*X` |  | Exhaust Flap state before minimum vehicle speed threshold is exceeded. Manual transmission  ✓ |
| `c_t_ef_ast` | constant | `0x70C93` | `0x0C93` | scalar | u8 le | `0.1*X` |  | Time delay for exhaust flap activation after engine start  ✓ |
| `c_vs_min_ef_at` | constant | `0x70DE3` | `0x0DE3` | scalar | u8 le | `1.0*X` |  | Minimum vehicle speed for exhaust flap activation. Automatic transmission  ✓ |
| `c_vs_min_ef_mt` | constant | `0x70DE4` | `0x0DE4` | scalar | u8 le | `1.0*X` |  | Minimum vehicle speed for exhaust flap activation. Manual transmission  ✓ |
| `ip_pvs_min_at_1_ef__n_32` | table | `0x77E5B` | `0x7E5B` | 5 | u8 le | `0.46875*X` | Y: `ldpm_n_32_27` | Minimum pedal input required to activate the exhaust flap in first gear. Automatic transmission  ✓ |
| `ip_pvs_min_at_2_ef__n_32` | table | `0x78000` | `0x8000` | 5 | u8 le | `0.46875*X` | Y: `ldpm_n_32_27` | Minimum pedal input required to activate the exhaust flap in second gear. Automatic transmission  ptr |
| `ip_pvs_min_at_3_ef__n_32` | table | `0x78005` | `0x8005` | 5 | u8 le | `0.46875*X` | Y: `ldpm_n_32_27` | Minimum pedal input required to activate the exhaust flap in third gear. Automatic transmission  ptr |
| `ip_pvs_min_at_4_ef__n_32` | table | `0x7800A` | `0x800A` | 5 | u8 le | `0.46875*X` | Y: `ldpm_n_32_27` | Minimum pedal input required to activate the exhaust flap in forth gear. Automatic transmission  ptr |
| `ip_pvs_min_at_5_ef__n_32` | table | `0x7800F` | `0x800F` | 5 | u8 le | `0.46875*X` | Y: `ldpm_n_32_27` | Minimum pedal input required to activate the exhaust flap in fifth gear. Automatic transmission  ptr |
| `ip_pvs_min_mt_1_ef__n_32` | table | `0x78014` | `0x8014` | 5 | u8 le | `0.46875*X` | Y: `ldpm_n_32_27` | Minimum pedal input required to activate the exhaust flap in first gear. Manual transmission  ✓ |
| `ip_pvs_min_mt_2_ef__n_32` | table | `0x78019` | `0x8019` | 5 | u8 le | `0.46875*X` | Y: `ldpm_n_32_27` | Minimum pedal input required to activate the exhaust flap in second gear. Manual transmission  ✓ |
| `ip_pvs_min_mt_3_ef__n_32` | table | `0x7801E` | `0x801E` | 5 | u8 le | `0.46875*X` | Y: `ldpm_n_32_27` | Minimum pedal input required to activate the exhaust flap in third gear. Manual transmission  ✓ |
| `ip_pvs_min_mt_4_ef__n_32` | table | `0x78023` | `0x8023` | 5 | u8 le | `0.46875*X` | Y: `ldpm_n_32_27` | Minimum pedal input required to activate the exhaust flap in forth gear. Manual transmission  ✓ |
| `ip_pvs_min_mt_5_ef__n_32` | table | `0x78028` | `0x8028` | 5 | u8 le | `0.46875*X` | Y: `ldpm_n_32_27` | Minimum pedal input required to activate the exhaust flap in fifth gear. Manual transmission  ✓ |
