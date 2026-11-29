# Knock

64 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_cycnr_ad_adc_knk` | constant | `0x7011C` | `0x011C` | scalar | u16 le | `1.0*X` |  | Number of combustion cycles for RON adjustment - Ignition advancment  ⚠ |
| `c_cycnr_ad_rtd_knk` | constant | `0x7011E` | `0x011E` | scalar | u16 le | `1.0*X` |  | Number of combustion cycles for RON adjustment - Ignition retardation  ⚠ |
| `c_cycnr_fac_ron_low_min` | constant | `0x70120` | `0x0120` | scalar | u16 le | `1.0*X` |  | Cycle counter before activating the low RON state  ✓ |
| `c_fac_ron_ad_min` | constant | `0x7068E` | `0x068E` | scalar | u16 le | `0.000015258789*X` |  | Minimum RON adaptation before detecting a low RON state  ✓ |
| `c_nl_crlc` | constant | `0x707C8` | `0x07C8` | scalar | u16 le | `0.000015258789*X+0.0000000002109592` |  | Knock - noise filtering factor in steady state  ✓ |
| `c_nl_crlc_tra` | constant | `0x707CA` | `0x07CA` | scalar | u16 le | `0.000015258789*X+0.0000000002109592` |  | Knock - noise filtering factor with engine speed and / or engine load dynamics active  ✓ |
| `c_nl_max` | constant | `0x707CC` | `0x07CC` | scalar | u16 le | `0.000077821012*X` |  | Maximum knock - noise level limitation  ✓ |
| `c_nl_min` | constant | `0x707CE` | `0x07CE` | scalar | u16 le | `0.000077821012*X` |  | Minimum knock - noise level limitation  ✓ |
| `c_cycnr_fac_ron` | constant | `0x70B41` | `0x0B41` | scalar | u8 le | `1.0*X` |  | Adjustment value for RON incrementation  ✓ |
| `c_fac_ron_ad_cold` | constant | `0x70B71` | `0x0B71` | scalar | u8 le | `0.0078125*X` |  | Update factor for RON adaptation after ecu initialisation if engine coolant temperature is lower than c_tco_fac_ron_min  ✓ |
| `c_fac_ron_ad_hot` | constant | `0x70B72` | `0x0B72` | scalar | u8 le | `0.0078125*X` |  | Update factor for RON adaptation after ecu initialisation if engine coolant temperature is greater than c_tco_fac_ron_max  ✓ |
| `c_fac_tra_knk` | constant | `0x70B8D` | `0x0B8D` | scalar | u8 le | `0.031246637*X+0.00010763193` |  | Correction factor for knock detection threshold calculation with engine speed and / or engine load dynamics active  ✓ |
| `c_iga_knk_ad_max` | constant | `0x70B9C` | `0x0B9C` | scalar | u8 le | `0.375*X-48.0` |  | Maximum allowed knock correction  ✓ |
| `c_iga_knk_ad_max_ron` | constant | `0x70B9D` | `0x0B9D` | scalar | u8 le | `0.375*X-48.0` |  | Maximum allowed knock correction during a low RON state  ✓ |
| `c_iga_knk_dif_max_min` | constant | `0x70B9E` | `0x0B9E` | scalar | u8 le | `0.375*X` |  |   ✓ |
| `c_iga_mv_knk_ron` | constant | `0x70BA2` | `0x0BA2` | scalar | u8 le | `0.375*X-48.0` |  | Maximum mean knock correction threshold to detect a low RON state  ✓ |
| `c_maf_iga_hys_knk` | constant | `0x70BC9` | `0x0BC9` | scalar | u8 le | `5.4470588*X` |  | Engine load hysteresis for knock control  ✓ |
| `c_maf_min_is_knk` | constant | `0x70BD3` | `0x0BD3` | scalar | u8 le | `5.4470588*X` |  |   ✓ |
| `c_n_iga_hys_knk` | constant | `0x70BEB` | `0x0BEB` | scalar | u8 le | `32.0*X` |  | Engine speed hysteresis for knock control  ✓ |
| `c_n_min_knk_ad_at` | constant | `0x70C14` | `0x0C14` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_min_knk_diag` | constant | `0x70C15` | `0x0C15` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_nl_fac_crlc` | constant | `0x70C29` | `0x0C29` | scalar | u8 le | `0.00048823529*X` |  | Filtering factor for calculation of the correction factor used to calculate the voltage controller amplifier gain  ✓ |
| `c_nl_fac_mmv_max` | constant | `0x70C2A` | `0x0C2A` | scalar | u8 le | `0.0078125*X` |  | Maximum value for the correction factor of the voltage controller amplifier gain  ✓ |
| `c_nl_fac_mmv_min` | constant | `0x70C2B` | `0x0C2B` | scalar | u8 le | `0.0078125*X` |  | Minimum value for the correction factor of voltage controller amplifier gain  ✓ |
| `c_tco_ad_min_knk` | constant | `0x70CD7` | `0x0CD7` | scalar | u8 le | `0.75*X-48.0` |  | Minimum engine coolant temperature for activation of RON knock adaptation  ✓ |
| `c_tco_fac_ron_max` | constant | `0x70CE8` | `0x0CE8` | scalar | u8 le | `0.75*X-48.0` |  | Engine coolant temperature threshold used with c_fac_ron_ad_hot  ✓ |
| `c_tco_fac_ron_min` | constant | `0x70CE9` | `0x0CE9` | scalar | u8 le | `0.75*X-48.0` |  | Engine coolant temperature threshold used with c_fac_ron_ad_cold  ✓ |
| `id_cycnr_n_grd_tra_knk__n` | table | `0x758DA` | `0x58DA` | 16 | u8 le | `1.0*X` | Y: `ldpm_n_32_8` | Cycle counter during which the dynmic engine load function stays active after triggering  ✓ |
| `id_fac_knks_thd__tia` | table | `0x75946` | `0x5946` | 6 | u8 le | `0.0078125*X` | Y: `ldp_tia__fac_knks_thd` |   ✓ |
| `id_fac_tra_n_cycnr_knk` | table | `0x7596C` | `0x596C` | 4 | u8 le | `1.0*X` | Y: `ldpm_n_32_23` | Knock control correction factor during dynamic engine load state  ✓ |
| `id_knkwb_0__n__maf` | table | `0x7599C` | `0x599C` | 16 × 4 | u8 le | `0.375*X` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | Beginning of knock detection window - Cylinder 1  ✓ |
| `id_knkwb_1__n__maf` | table | `0x759DC` | `0x59DC` | 16 × 4 | u8 le | `0.375*X` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | Beginning of knock detection window - Cylinder 5  ptr |
| `id_knkwb_2__n__maf` | table | `0x75A1C` | `0x5A1C` | 16 × 4 | u8 le | `0.375*X` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | Beginning of knock detection window - Cylinder 3  ptr |
| `id_knkwb_3__n__maf` | table | `0x75A5C` | `0x5A5C` | 16 × 4 | u8 le | `0.375*X` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | Beginning of knock detection window - Cylinder 6  ptr |
| `id_knkwb_4__n__maf` | table | `0x75A9C` | `0x5A9C` | 16 × 4 | u8 le | `0.375*X` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | Beginning of knock detection window - Cylinder 2  ptr |
| `id_knkwb_5__n__maf` | table | `0x75ADC` | `0x5ADC` | 16 × 4 | u8 le | `0.375*X` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | Beginning of knock detection window - Cylinder 4  ptr |
| `id_knkwe_0__n__maf` | table | `0x75B1C` | `0x5B1C` | 16 × 4 | u8 le | `0.375*X+12.0` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | End of knock detection window - Cylinder 1  ptr |
| `id_knkwe_1__n__maf` | table | `0x75B5C` | `0x5B5C` | 16 × 4 | u8 le | `0.375*X+12.0` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | End of knock detection window - Cylinder 5  ptr |
| `id_knkwe_2__n__maf` | table | `0x75B9C` | `0x5B9C` | 16 × 4 | u8 le | `0.375*X+12.0` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | End of knock detection window - Cylinder 3  ptr |
| `id_knkwe_3__n__maf` | table | `0x75BDC` | `0x5BDC` | 16 × 4 | u8 le | `0.375*X+12.0` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | End of knock detection window - Cylinder 6  ptr |
| `id_knkwe_4__n__maf` | table | `0x75C1C` | `0x5C1C` | 16 × 4 | u8 le | `0.375*X+12.0` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | End of knock detection window - Cylinder 2  ptr |
| `id_knkwe_5__n__maf` | table | `0x75C5C` | `0x5C5C` | 16 × 4 | u8 le | `0.375*X+12.0` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | End of knock detection window - Cylinder 4  ptr |
| `id_maf_min_knk_ad__n` | table | `0x75CA2` | `0x5CA2` | 16 | u8 le | `5.4470588*X` | Y: `ldpm_n_32_8` | Minimum engine load for activation of knock adaptation  ✓ |
| `id_maf_min_knk_ad_2__n` | table | `0x75CB2` | `0x5CB2` | 16 | u8 le | `5.4470588*X` | Y: `ldpm_n_32_8` | Minimum engine load for activation of RON knock adaptation  ✓ |
| `id_n_grd_max_knk__n` | table | `0x75CEC` | `0x5CEC` | 16 | u8 le | `32.0*X` | Y: `ldpm_n_32_8` | Engine speed gradient threshold to detect dynamic engine speed state  ✓ |
| `ip_fac_knk_0__n__maf` | table | `0x768DB` | `0x68DB` | 16 × 4 | u8 le | `0.031247059*X` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | Multiplicative factor for knock detection threshold - Cylinder 1  ✓ |
| `ip_fac_knk_1__n__maf` | table | `0x7691B` | `0x691B` | 16 × 4 | u8 le | `0.031247059*X` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | Multiplicative factor for knock detection threshold - Cylinder 5  ptr |
| `ip_fac_knk_2__n__maf` | table | `0x7695B` | `0x695B` | 16 × 4 | u8 le | `0.031247059*X` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | Multiplicative factor for knock detection threshold - Cylinder 2  ptr |
| `ip_fac_knk_3__n__maf` | table | `0x7699B` | `0x699B` | 16 × 4 | u8 le | `0.031247059*X` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | Multiplicative factor for knock detection threshold - Cylinder 6  ptr |
| `ip_fac_knk_4__n__maf` | table | `0x769DB` | `0x69DB` | 16 × 4 | u8 le | `0.031247059*X` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | Multiplicative factor for knock detection threshold - Cylinder 2  ptr |
| `ip_fac_knk_5__n__maf` | table | `0x76A1B` | `0x6A1B` | 16 × 4 | u8 le | `0.031247059*X` | X: `ldpm_maf_5`, Y: `ldpm_n_32_8` | Multiplicative factor for knock detection threshold - Cylinder 4  ptr |
| `ip_fac_knk_diag__tia__tco` | table | `0x76A5B` | `0x6A5B` | 4 × 4 | u8 le | `0.00390625*X+0.00390625` | X: `ldp_tco__fac_knk_diag`, Y: `ldp_tia__fac_knk_diag` |   ✓ |
| `ip_fac_toil_facron__toil__facron` | table | `0x76C5B` | `0x6C5B` | 4 × 4 | u8 le | `0.00390625*X` | X: `ldp_fac_ron_ad__fac_toil_facron`, Y: `ldp_toil__fac_toil_facron` |   ✓ |
| `ip_gain_knk__n` | table | `0x76CA5` | `0x6CA5` | 8 | u8 le | `0.00390625*X+0.00390625` | Y: `ldpm_n_32_12` | Knock signal gain  ✓ |
| `ip_iga_knk_diag__n__maf` | table | `0x76E41` | `0x6E41` | 8 × 8 | u8 le | `0.375*X-23.625` | X: `ldpm_maf_14`, Y: `ldpm_n_32_12` |   ✓ |
| `ip_iga_knk_diag_ron__n__maf` | table | `0x76E81` | `0x6E81` | 8 × 8 | u8 le | `0.375*X-23.625` | X: `ldpm_maf_14`, Y: `ldpm_n_32_12` |   ✓ |
| `ip_maf_min_knk__n__tco` | table | `0x77AA0` | `0x7AA0` | 8 × 4 | u8 le | `5.4470588*X` | X: `ldpm_tco_24`, Y: `ldpm_n_32_12` | Engine load threshold for activation of knock control  ✓ |
| `ip_maf_min_knk_ron__n__tco` | table | `0x77AC0` | `0x7AC0` | 8 × 4 | u8 le | `5.4470588*X` | X: `ldpm_tco_24`, Y: `ldpm_n_32_12` | Engine load threshold for activation of knock control during a low RON state  ✓ |
| `ip_nl_sp__n` | table | `0x77CBB` | `0x7CBB` | 8 | u8 le | `0.02*X` | Y: `ldpm_n_32_12` | Noise level threshold for knock signal amplification  ✓ |
| `id_add_knk__n` | table | `0x791E9` | `0x91E9` | 16 | s8 le | `0.02*X+0.0000000098039217` | Y: `ldpm_n_32_8` | Additive factor for knock detection threshold calculation  ✓ |
| `id_iga_inc_knk__n` | table | `0x7920A` | `0x920A` | 16 | u16 le | `0.0014648439*X+0.00000015610694` | Y: `ldpm_n_32_8` | Lnock correction increment value when no knock is detected  ✓ |
| `ip_fac_ron_dec__n` | table | `0x7A268` | `0xA268` | 4 | u16 le | `0.000015258789*X` | Y: `ldpm_n_32_52` | RON decrement factor  ✓ |
| `ip_fac_ron_inc__n` | table | `0x7A270` | `0xA270` | 4 | u16 le | `0.000015258789*X` | Y: `ldpm_n_32_52` | RON increment factor  ✓ |
| `id_map_grd_tra_knk__n` | table | `0x7EB8C` | `0xEB8C` | 4 | s16 le | `0.16584171*X+0.041460356` | Y: `ldpm_n_32_16` | Calculated manifold air pressure gradient threshold to detect dynamic engine load state  ✓ |
