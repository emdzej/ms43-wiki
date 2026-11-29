# Clutch Switch

15 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_iga_lgrd_cs_is` | constant | `0x706B2` | `0x06B2` | scalar | u16 le | `0.0014648439*X+0.00000015610694` |  |   ✓ |
| `c_iga_lgrd_cs_is_ch_2` | constant | `0x706B4` | `0x06B4` | scalar | u16 le | `0.0014648439*X+0.00000015610694` |  | "C_IGA_LGRD_CS_IS"  ✓ |
| `c_n_min_tra_cs` | constant | `0x707B6` | `0x07B6` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_t_dly_cs_diag` | constant | `0x70872` | `0x0872` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_maf_min_cs_diag` | constant | `0x70BD1` | `0x0BD1` | scalar | u8 le | `5.4470588*X` |  |   ✓ |
| `c_n_min_cs_diag` | constant | `0x70C0F` | `0x0C0F` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_sp_dec_cs` | constant | `0x70C22` | `0x0C22` | scalar | u8 le | `0.03125*X` |  |   ✓ |
| `c_n_sp_inc_cs` | constant | `0x70C23` | `0x0C23` | scalar | u8 le | `0.03125*X` |  |   ✓ |
| `c_t_max_cs` | constant | `0x70CA1` | `0x0CA1` | scalar | u8 le | `10.0*X` |  |   ✓ |
| `ip_fac_iga_cs_is__n_dif` | table | `0x7680E` | `0x680E` | 4 | u8 le | `0.0078125*X` | Y: `ldp_n_dif__fac_iga_cs_is` | Weighting factor for ip_iga_cs_is__toil  ✓ |
| `ip_iga_cs_is__toil` | table | `0x76E19` | `0x6E19` | 6 | u8 le | `0.375*X-48.0` | Y: `ldpm_toil_6` | Ignition setpoint modifier for drive-off-support - manual transmission  ✓ |
| `ip_iga_cs_is_amt__toil` | table | `0x76E1F` | `0x6E1F` | 6 | u8 le | `0.375*X-48.0` | Y: `ldpm_toil_6` | Ignition setpoint modifier for drive-off-support - automated manual transmission  ✓ |
| `ip_t_n_sp_add_cs_pas__tco_st` | table | `0x78295` | `0x8295` | 8 | u8 le | `3.2*X` | Y: `ldpm_tco_st_2` |   ✓ |
| `ip_n_sp_add_cs__toil` | table | `0x7B620` | `0xB620` | 6 | u16 le | `0.03125*X` | Y: `ldpm_toil_6` | Idle speed modifier for drive-off-support - manual transmission  ✓ |
| `ip_n_sp_add_cs_amt__toil` | table | `0x7B62C` | `0xB62C` | 6 | u16 le | `0.03125*X` | Y: `ldpm_toil_6` | Idle speed modifier for drive-off-support - automated manual transmission  ✓ |
