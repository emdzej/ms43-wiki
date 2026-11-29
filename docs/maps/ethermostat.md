# eThermostat

22 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_n_min_ect_plaus_diag` | constant | `0x70C11` | `0x0C11` | scalar | u8 le | `32.0*X` |  | Minimum engine speed for electric coolant thermostat diagnosis  ✓ |
| `c_tam_min_hys_ect` | constant | `0x70CD3` | `0x0CD3` | scalar | u8 le | `1.0*X` |  | Hysteresis for minimum ambient temperature threshold for electric coolant thermostat activation  ✓ |
| `c_tco_bol_ect` | constant | `0x70CD8` | `0x0CD8` | scalar | u8 le | `0.75*X-48.0` |  | Target coolant temperature if an external low coolant temperature request has been received  ✓ |
| `c_tco_ex_hys_ect` | constant | `0x70CE3` | `0x0CE3` | scalar | u8 le | `0.75*X` |  | Hysteresis for maximim radiator outlet temperature threshold  ✓ |
| `c_tco_ex_max_ect` | constant | `0x70CE4` | `0x0CE4` | scalar | u8 le | `0.75*X-48.0` |  | Maximum radiator outlet temperature threshold. When exceeded target coolant temperature will be set to c_tco_sp_tco_ex_max  ✓ |
| `c_tco_min_ect` | constant | `0x70CFD` | `0x0CFD` | scalar | u8 le | `0.75*X-48.0` |  | Minimum coolant temperature threshold for full energization of the electric coolant thermostat  ✓ |
| `c_tco_sp_tco_ex_max` | constant | `0x70D12` | `0x0D12` | scalar | u8 le | `0.75*X-48.0` |  | Target coolant temperature if c_tco_ex_max_ect is exceeded  ✓ |
| `c_tco_sp_tia_max` | constant | `0x70D13` | `0x0D13` | scalar | u8 le | `0.75*X-48.0` |  | Target coolant temperature if c_toil_max_ect or c_tia_max_ect are exceeded  ✓ |
| `c_tco_sp_toil_min` | constant | `0x70D14` | `0x0D14` | scalar | u8 le | `0.75*X-48.0` |  | Target coolant temperature until the thresholds set by c_toil_min_ect, c_tam_min_ect, and c_tia_min_ect are exceeded  ✓ |
| `c_tia_hys_ect` | constant | `0x70D42` | `0x0D42` | scalar | u8 le | `0.75*X` |  | Hysteresis for minimum intake air temperature threshold for electric coolant thermostat activation  ✓ |
| `c_tia_max_ect` | constant | `0x70D44` | `0x0D44` | scalar | u8 le | `0.75*X-48.0` |  | Maximum intake air temperature threshold. When exceeded target coolant temperature will be set to c_tco_sp_tia_max  ✓ |
| `c_tia_min_ect` | constant | `0x70D46` | `0x0D46` | scalar | u8 le | `0.75*X-48.0` |  | Minimum intake air temperature threshold for electric coolant thermostat activation  ✓ |
| `c_tia_min_hys_ect` | constant | `0x70D47` | `0x0D47` | scalar | u8 le | `0.75*X` |  | Hysteresis for minimum intake air temperature threshold for electric coolant thermostat activation  ✓ |
| `c_toil_hys_ect` | constant | `0x70E1E` | `0x0E1E` | scalar | u8 le | `0.79607843*X` |  | Hysteresis for oil temperature threshold for electric coolant thermostat activation  ✓ |
| `c_toil_max_ect` | constant | `0x70E1F` | `0x0E1F` | scalar | u8 le | `0.79607843*X-48.0` |  | Maximum oil temperature threshold. When exceeded target coolant temperature will be set to c_tco_sp_tia_max  ✓ |
| `c_toil_min_ect` | constant | `0x70E20` | `0x0E20` | scalar | u8 le | `0.79607843*X-48.0` |  | Minimum oil temperature threshold for electric coolant thermostat activation  ✓ |
| `c_tam_min_ect` | constant | `0x70E36` | `0x0E36` | scalar | s8 le | `1.0*X` |  | Minimum ambient temperature threshold for electric coolant thermostat activation  ✓ |
| `id_ectpwm_add__n__tco_sp` | table | `0x758FA` | `0x58FA` | 8 × 8 | u8 le | `0.390625*X` | X: `ldp_tco_sp__ectpwm_add`, Y: `ldp_n_32__ectpwm_add` | Required electric coolant thermostat duty cycle to achieve coolant temperature setpoint  ✓ |
| `id_tco_sp_ect__n__maf_sub` | table | `0x75E8F` | `0x5E8F` | 12 × 6 | u8 le | `0.75*X-48.0` | X: `ldpm_maf_sub_diag_1`, Y: `ldpm_n_32_28` | Target coolant temperature when c_toil_min_ect, c_tam_min_ect, and c_tia_min_ect are exceeded - AC off  ✓ |
| `id_tco_sp_ect_acin__n__maf_sub` | table | `0x75ED7` | `0x5ED7` | 12 × 6 | u8 le | `0.75*X-48.0` | X: `ldpm_maf_sub_diag_1`, Y: `ldpm_n_32_28` | Target coolant temperature Target coolant temperature when c_toil_min_ect, c_tam_min_ect, and c_tia_min_ect are exceeded - AC on  ✓ |
| `ip_ectpwm_i__tco_dif` | table | `0x7662F` | `0x662F` | 8 | u8 le | `0.048823529*X-6.25` |  | Electric coolant thermostat I component  ✓ |
| `ip_ectpwm_p__tco_dif` | table | `0x76637` | `0x6637` | 8 | u8 le | `0.3906251*X-50.0` | Y: `ldp_tco_dif__ectpwm_p` | Electric coolant thermostat P component  ✓ |
