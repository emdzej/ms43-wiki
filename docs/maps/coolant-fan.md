# Coolant Fan

23 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `t_n_perc_ecf_as` | constant | `0x700A2` | `0x00A2` | scalar | u8 le | `0.3906251*X-50.0` |  | Electric coolant fan duty cycle offset  ✓ |
| `t_n_perc_ecf_as` | constant | `0x700A2` | `0x00A2` | scalar | u8 le | `0.3906251*X-50.0` |  | Electric coolant fan duty cycle offset  ✓ |
| `c_ecfpwm_act_ecf` | constant | `0x70B49` | `0x0B49` | scalar | u8 le | `0.390625*X` |  | Minimum electric coolant fan control pulse width modulation from speed stage c_n_perc_act_ecf  ✓ |
| `c_ecfpwm_max` | constant | `0x70B4A` | `0x0B4A` | scalar | u8 le | `0.390625*X` |  | Maximum electric coolant fan control pulse width modulation  ✓ |
| `c_ecfpwm_min` | constant | `0x70B4B` | `0x0B4B` | scalar | u8 le | `0.390625*X` |  | Minimum electric coolant fan control pulse width modulation  ✓ |
| `c_n_ecf_hys` | constant | `0x70BE7` | `0x0BE7` | scalar | u8 le | `0.062509802*X` |  | Electric coolant fan speed hysteresis  ✓ |
| `c_n_perc_act_ecf` | constant | `0x70C1D` | `0x0C1D` | scalar | u8 le | `0.390625*X` |  | Electric coolant fan duty cycle during self diagnostic  ✓ |
| `c_n_perc_ecf_lgrd` | constant | `0x70C1E` | `0x0C1E` | scalar | u8 le | `0.098039216*X` |  | Limitation gradient for electric coolant fan duty cycle during self diagnostic  ✓ |
| `c_t_n_ecf_ast` | constant | `0x70CB3` | `0x0CB3` | scalar | u8 le | `0.2*X+0.2` |  | Time delay after start for electric coolant fan activation  ✓ |
| `c_t_n_perc_ecf_act` | constant | `0x70CB4` | `0x0CB4` | scalar | u8 le | `0.2*X+0000000000000000` |  | Time condition for electric coolant fan during self diagnostic  ✓ |
| `c_tco_ex_max_vs` | constant | `0x70CE5` | `0x0CE5` | scalar | u8 le | `0.75*X-48.0` |  | Radiator outlet temperature threshold for vehicle speed correction of electric coolant fan speed  ✓ |
| `c_tco_ex_max_vs_hys` | constant | `0x70CE6` | `0x0CE6` | scalar | u8 le | `0.75*X` |  | Hysteresis for radiator outlet temperature threshold for vehicle speed correction of electric coolant fan speed  ✓ |
| `c_vb_ecf` | constant | `0x70D85` | `0x0D85` | scalar | u8 le | `0.10196078*X` |  | Reference voltage for the engine coolant fan  ✓ |
| `c_vb_grd_max` | constant | `0x70D94` | `0x0D94` | scalar | u8 le | `0.10196078*X` |  | Voltage gradient for engine coolant fan voltage filtering  ✓ |
| `id_ecfpwm_igk_off__temp_cat` | table | `0x758F4` | `0x58F4` | 6 | u8 le | `0.390625*X` | Y: `ldpm_temp_mmv_sub_cat_1` | Electric coolant fan duty cycle vs. catalyst temperature during ignition off  ✓ |
| `id_n_ecf_min_accin__n_ecf` | table | `0x75CDC` | `0x5CDC` | 16 | u8 le | `0.062509802*X` | Y: `ldp_n_ecf__n_ecf_min_accin` | Electric coolant fan minimum speed stage CAN-bus request  ✓ |
| `ip_cur_cns_ecf__ecfpwm_ecf` | table | `0x764FE` | `0x64FE` | 5 | u8 le | `1.0*X-128.0` | Y: `ldp_ecfpwm_ecf__cur_cnf_ecf` |   ✓ |
| `ip_n_ecf__tco_ex` | table | `0x77C7E` | `0x7C7E` | 6 | u8 le | `0.062509802*X` | Y: `ldp_tco_ex__n_ecf` | electric coolant fan minimum speed stage vs. radiator outlet temperature  ✓ |
| `ip_n_ecf_temp_cat__temp_cat` | table | `0x77C84` | `0x7C84` | 6 | u8 le | `0.062509802*X` | Y: `ldpm_temp_mmv_sub_cat_1` | Electric coolant fan minimum speed stage vs. catalyst temperature  ✓ |
| `ip_n_ecf_vs_cor__vs` | table | `0x77C8A` | `0x7C8A` | 5 | u8 le | `0.00390625*X` | Y: `ldp_vs__n_ecf_vs_cor` | Vehicle speed correction of electric coolant fan speed  ✓ |
| `ip_n_perc_ecf__n_ecf_cor_fil` | table | `0x77CAD` | `0x7CAD` | 6 | u8 le | `0.390625*X` | Y: `ldp_n_ecf_cor_fil__n_perc_ecf` | Electric coolant fan control pulse width modulation  ✓ |
| `ip_pow_loss_ecf__ecfpwm_ecf` | table | `0x77CDD` | `0x7CDD` | 6 | u8 le | `20.0*X` | Y: `ldp_ecfpwm_ecf__pow_loss_ecf` | Electric coolant fan power draw during activation  ✓ |
| `ip_dist_min__tco_st` | table | `0x79E68` | `0x9E68` | 8 | u16 le | `1.0*X` | Y: `ldp_tco_st__dist` |   ✓ |
