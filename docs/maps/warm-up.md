# Warm Up

4 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_tco_swi_wup` | constant | `0x70D22` | `0x0D22` | scalar | u8 le | `0.75*X-48.0` |  | Minimum coolant temperature before activating warm-up state  ✓ |
| `ip_ti_tco_wup__tco__tco_st` | table | `0x78EDE` | `0x8EDE` | 8 × 3 | u8 le | `0.0078125*X` | X: `ldpm_tco_st_10`, Y: `ldpm_tco_14` | Warm-up deactivation factor without torque reduction intervention  ✓ |
| `ip_ti_tco_wup_is__tco__tco_st` | table | `0x78EF6` | `0x8EF6` | 8 × 3 | u8 le | `0.0078125*X` | X: `ldpm_tco_st_10`, Y: `ldpm_tco_14` | Warm-up deactivation factor without torque reduction intervention during idle  ✓ |
| `ip_t_ast_swi_wup__km_ctr` | table | `0x7BC1A` | `0xBC1A` | 4 | u16 le | `0.1*X` | Y: `ldpm_km_ctr_1` | Time delay before activating the warm up state after start  ✓ |
