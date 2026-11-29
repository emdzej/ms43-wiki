# Full Load Detection

13 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_lam_mv_dif_cp_fl` | constant | `0x70712` | `0x0712` | scalar | u16 le | `0.0015258789*X-50.0` |  |   ✓ |
| `c_n_max_cp_fl` | constant | `0x70BF4` | `0x0BF4` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_max_fl` | constant | `0x70BFB` | `0x0BFB` | scalar | u8 le | `32.0*X` |  | Maximum engine speed for time limited full load (Time limited full load doesn't seem to be implemented in the code)  ✓ |
| `c_n_min_fl` | constant | `0x70C12` | `0x0C12` | scalar | u8 le | `32.0*X` |  | Minimum engine speed for full load detection  ✓ |
| `c_pvs_fl_accin` | constant | `0x70C3E` | `0x0C3E` | scalar | u8 le | `0.46875*X` |  | Accelerator pedal position threshold for full load detection - AC on  ✓ |
| `c_tco_min_fl` | constant | `0x70CFE` | `0x0CFE` | scalar | u8 le | `0.75*X-48.0` |  | Minimum coolant temperature for full load detection after engine start if c_vs_min_fl has not been exceeded. When either of those criterias are met once full load will be activated when the pvs_fl values are exceeded  ✓ |
| `c_vs_max_fl` | constant | `0x70DD8` | `0x0DD8` | scalar | u8 le | `1.0*X` |  | Maximum vehicle speed before time limited full load can be activated (Time limited full load doesn't seem to be implemented in the code)  ✓ |
| `c_vs_min_fl` | constant | `0x70DE5` | `0x0DE5` | scalar | u8 le | `1.0*X` |  | Minimum vehicle speed for full load detection after engine start if c_tco_min_fl has not been exceeded. When either of those criterias are met once full load will be activated when the pvs_fl values are exceeded  ✓ |
| `id_pvs_fl__n` | table | `0x75D6F` | `0x5D6F` | 16 | u8 le | `0.46862745*X` | Y: `ldpm_n_11` | Accelerator pedal position threshold for full load detection  ✓ |
| `id_pvs_fl_ivvt__n` | table | `0x75D7F` | `0x5D7F` | 16 | u8 le | `0.46862745*X` | Y: `ldpm_n_11` | Accelerator pedal position threshold for full load detection - Vanos  ✓ |
| `id_pvs_fl_vim__n_vim` | table | `0x75D8F` | `0x5D8F` | 8 | u8 le | `0.46862745*X` | Y: `ldp_n_vim__pvs_fl_vim` | Accelerator pedal position threshold for full load detection - DISA  ✓ |
| `id_t_max_fl__gear` | table | `0x75E51` | `0x5E51` | 6 | u8 le | `1.0*X` | Y: `ldpm_gear_1` | Maximum time in the full load state. Manual transmission. (Does not seem to be used in the code)  ✓ |
| `id_t_max_fl_at__gear` | table | `0x75E57` | `0x5E57` | 6 | u8 le | `1.0*X` | Y: `ldpm_gear_1` | Maximum time in the full load state. Automatic transmission. (Does not seem to be used in the code)  ✓ |
