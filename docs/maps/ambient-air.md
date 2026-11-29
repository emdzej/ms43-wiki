# Ambient Air

26 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_amp_hys` | constant | `0x700C8` | `0x00C8` | scalar | u16 le | `0.082921489*X` |  | Maximum value between two acquired ambient pressure values  ✓ |
| `c_amp_ref` | constant | `0x700CA` | `0x00CA` | scalar | u16 le | `0.082921489*X` |  | Reference value of the ambient pressure  ✓ |
| `c_fac_amp_max` | constant | `0x70684` | `0x0684` | scalar | u16 le | `0.000030517585*X` |  | Maximum value for ambient pressure factor  ✓ |
| `c_fac_amp_min` | constant | `0x70686` | `0x0686` | scalar | u16 le | `0.000030517585*X` |  | Minimum value for ambient pressure factor  ✓ |
| `c_t_ast_max_tam_diag` | constant | `0x70848` | `0x0848` | scalar | u16 le | `0.1*X` |  |   ✓ |
| `c_t_es_min_tam_diag` | constant | `0x708B6` | `0x08B6` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_t_vs_min_vld_tam_err` | constant | `0x7092A` | `0x092A` | scalar | u16 le | `0.1*X` |  |   ✓ |
| `c_v_amp_max_diag` | constant | `0x709D4` | `0x09D4` | scalar | u16 le | `0.0048828125*X` |  | Maximum voltage for ambient pressure sensor diagnosis  ✓ |
| `c_v_amp_min_diag` | constant | `0x709D6` | `0x09D6` | scalar | u16 le | `0.0048828125*X` |  | Minimum voltage for ambient pressure sensor diagnosis  ✓ |
| `c_v_var_amp` | constant | `0x709F4` | `0x09F4` | scalar | u16 le | `0.0048828125*X` |  |   ✓ |
| `c_amp_crlc` | constant | `0x70AF7` | `0x0AF7` | scalar | u8 le | `0.00390625*X` |  | Correlation constant for the compensation of the noise signal of the ambient pressure signal  ✓ |
| `c_fac_cor_amp` | constant | `0x70B55` | `0x0B55` | scalar | u8 le | `0.00390625*X` |  | Idle valve load correction factor vs. ambient pressure  ✓ |
| `c_t_tam_dif_max_err` | constant | `0x70CC4` | `0x0CC4` | scalar | u8 le | `0.1*X` |  |   ✓ |
| `c_tam_dif_max_err` | constant | `0x70CCF` | `0x0CCF` | scalar | u8 le | `0.75*X` |  |   ✓ |
| `c_tam_dif_plaus_min` | constant | `0x70CD0` | `0x0CD0` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_tam_dif_st_end` | constant | `0x70CD1` | `0x0CD1` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_tam_hys` | constant | `0x70CD2` | `0x0CD2` | scalar | u8 le | `1.0*X` |  | Ambient temperature hysteresis for heating request  ✓ |
| `c_tco_min_tam_diag` | constant | `0x70D09` | `0x0D09` | scalar | u8 le | `0.75*X-48.0` |  |   ✓ |
| `c_vs_min_vld_tam_err` | constant | `0x70DEA` | `0x0DEA` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_ref_tam` | constant | `0x70E31` | `0x0E31` | scalar | s8 le | `1.0*X` |  | Reference ambient temperature  ✓ |
| `c_tam_max_tam_diag` | constant | `0x70E34` | `0x0E34` | scalar | s8 le | `1.0*X` |  |   ✓ |
| `c_tam_max_tia_plaus_diag` | constant | `0x70E35` | `0x0E35` | scalar | s8 le | `1.0*X` |  |   ✓ |
| `c_tam_min_tam_diag` | constant | `0x70E38` | `0x0E38` | scalar | s8 le | `1.0*X` |  |   ✓ |
| `c_tam_min_tia_plaus_diag` | constant | `0x70E3A` | `0x0E3A` | scalar | s8 le | `1.0*X` |  |   ✓ |
| `c_tam_sub` | constant | `0x70E3C` | `0x0E3C` | scalar | s8 le | `1.0*X` |  | Substitute ambient temperature in case of ambient temperature sensor failure  ✓ |
| `ip_amp_raw_cor__vs` | table | `0x79592` | `0x9592` | 8 | u16 le | `0.082921488*X-2717.1713` | Y: `ldp_vs__amp_raw_cor` | Correlation table for the linearization of the ambient pressure with the vehicle speed  ✓ |
