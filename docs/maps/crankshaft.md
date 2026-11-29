# Crankshaft

8 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_t_es_sync_max` | constant | `0x708BA` | `0x08BA` | scalar | u16 le | `0.01*X` |  | Maximum engine stop time after engine back rotation detection to switch to default sync parameters  ✓ |
| `c_t_tooth_max` | constant | `0x70914` | `0x0914` | scalar | u16 le | `0.0053333333*X` |  | Maximum tooth-time when engine back rotation detection is inactive  ✓ |
| `c_crk_vld_tooth` | constant | `0x70B2B` | `0x0B2B` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_crk_vld_tooth_sync_lock` | constant | `0x70B2C` | `0x0B2C` | scalar | u8 le | `1.0*X` |  | Delay synchronization for this number of teeth after engine back rotation is detected  ✓ |
| `c_t_sync_lock` | constant | `0x70CC2` | `0x0CC2` | scalar | u8 le | `0.0099999998*X` |  | Synchronization lock time caused by engine back rotation (Tooth)  ✓ |
| `c_t_sync_lock_cam` | constant | `0x70CC3` | `0x0CC3` | scalar | u8 le | `0.0099999998*X` |  | Synchronization lock time caused by engine back rotation (Cam)  ✓ |
| `c_vb_min_sync` | constant | `0x70D91` | `0x0D91` | scalar | u8 le | `0.10196078*X` |  |   ✓ |
| `id_t_tooth_max__vb__tco` | table | `0x79496` | `0x9496` | 6 × 6 | u16 le | `0.0053333333*X` | X: `ldp_tco__t_tooth_max`, Y: `ldp_vb__t_tooth_max` | Maximum tooth-time when engine back rotation detection is active  ✓ |
