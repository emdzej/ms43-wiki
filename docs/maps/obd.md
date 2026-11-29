# OBD

3 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_obd_diag_state` | constant | `0x70C37` | `0x0C37` | scalar | u8 le | `1.0*X` |  | Represent which OBD standard the ecu complies to  ✓ |
| `ip_load_clc__amp_mes` | table | `0x77980` | `0x7980` | 6 | u8 le | `0.0078431373*X` | Y: `ldp_amp_mes__ip_load_clc` |   ✓ |
| `ip_load_clc__n_32__maf_mes` | table | `0x77986` | `0x7986` | 8 × 8 | u8 le | `0.0039215686*X` | X: `ldp_maf_mes__ip_load_clc`, Y: `ldp_n_32__ip_load_clc` |   ✓ |
