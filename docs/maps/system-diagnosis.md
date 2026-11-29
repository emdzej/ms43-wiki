# System Diagnosis

47 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_acr_diag_ivvt_t_ex_hld_pos` | constant | `0x700BC` | `0x00BC` | scalar | u16 le | `0.01*X` |  |   ✓ |
| `c_acr_diag_ivvt_t_in_hld_pos` | constant | `0x700BE` | `0x00BE` | scalar | u16 le | `0.01*X` |  |   ✓ |
| `c_acr_diag_mtc_max` | constant | `0x700C0` | `0x00C0` | scalar | u16 le | `0.0072941464*X` |  | System diagnostics - Maximum throttle setpoint  ✓ |
| `c_acr_diag_mtc_min` | constant | `0x700C2` | `0x00C2` | scalar | u16 le | `0.0072941464*X` |  | System diagnostics - Minimum throttle setpoint  ✓ |
| `c_acr_diag_vs_fil_max` | constant | `0x700C4` | `0x00C4` | scalar | u16 le | `0.0078124999*X` |  | System diagnostics - Maximum vehicle speed for system diagnostics  ✓ |
| `c_acr_diag_can_icl_max` | constant | `0x70ACC` | `0x0ACC` | scalar | u8 le | `0.75*X-48.0` |  | System diagnostics - Maximum coolant temperature setpoint for instrument cluster temperature guage  ✓ |
| `c_acr_diag_cppwm_max` | constant | `0x70ACD` | `0x0ACD` | scalar | u8 le | `0.390625*X` |  | System diagnostics - Maximum canister purge valve duty cycle  ✓ |
| `c_acr_diag_cppwm_min` | constant | `0x70ACE` | `0x0ACE` | scalar | u8 le | `0.390625*X` |  | System diagnostics - Minimum canister purge valve duty cycle  ✓ |
| `c_acr_diag_ecfpwm_max` | constant | `0x70ACF` | `0x0ACF` | scalar | u8 le | `0.390625*X` |  | System diagnostics - Maximum electric cooling fan duty cycle  ✓ |
| `c_acr_diag_ecfpwm_min` | constant | `0x70AD0` | `0x0AD0` | scalar | u8 le | `0.390625*X` |  | System diagnostics - Minimum electric cooling fan duty cycle  ✓ |
| `c_acr_diag_ectpwm_max` | constant | `0x70AD1` | `0x0AD1` | scalar | u8 le | `0.390625*X` |  | System diagnostics - Maximum electric coolant thermostat duty cycle  ✓ |
| `c_acr_diag_ectpwm_min` | constant | `0x70AD2` | `0x0AD2` | scalar | u8 le | `0.390625*X` |  | System diagnostics - Minimum electric coolant thermostat duty cycle  ✓ |
| `c_acr_diag_isapwm_max` | constant | `0x70AD3` | `0x0AD3` | scalar | u8 le | `0.390625*X` |  | System diagnostics - Maximum idle valve duty cycle  ✓ |
| `c_acr_diag_isapwm_min` | constant | `0x70AD4` | `0x0AD4` | scalar | u8 le | `0.390625*X` |  | System diagnostics - Minimum idle valve duty cycle  ✓ |
| `c_acr_diag_iv_max` | constant | `0x70AD5` | `0x0AD5` | scalar | u8 le | `0.010666667*X` |  | System diagnostics - Maximum injection time  ✓ |
| `c_acr_diag_iv_min` | constant | `0x70AD6` | `0x0AD6` | scalar | u8 le | `0.010666667*X` |  | System diagnostics - Minimum injection time  ✓ |
| `c_acr_diag_iv_t_per_max` | constant | `0x70AD7` | `0x0AD7` | scalar | u8 le | `10.0*X` |  |   ✓ |
| `c_acr_diag_iv_t_per_min` | constant | `0x70AD8` | `0x0AD8` | scalar | u8 le | `10.0*X` |  |   ✓ |
| `c_acr_diag_ivvt_ducy_ex_max` | constant | `0x70AD9` | `0x0AD9` | scalar | u8 le | `0.390625*X` |  | System diagnostics - Maximum exhaust vanos duty cycle  ✓ |
| `c_acr_diag_ivvt_ducy_ex_min` | constant | `0x70ADA` | `0x0ADA` | scalar | u8 le | `0.390625*X` |  | System diagnostics - Minimum exhaust vanos duty cycle  ✓ |
| `c_acr_diag_ivvt_ducy_in_max` | constant | `0x70ADB` | `0x0ADB` | scalar | u8 le | `0.390625*X` |  | System diagnostics - Maximum intake vanos duty cycle  ✓ |
| `c_acr_diag_ivvt_ducy_in_min` | constant | `0x70ADC` | `0x0ADC` | scalar | u8 le | `0.390625*X` |  | System diagnostics - Minimum intake vanos duty cycle  ✓ |
| `c_acr_diag_ivvt_n_max` | constant | `0x70ADD` | `0x0ADD` | scalar | u8 le | `32.0*X` |  | System diagnostics - Maximum engine speed for vanos testing  ✓ |
| `c_acr_diag_ivvt_n_min` | constant | `0x70ADE` | `0x0ADE` | scalar | u8 le | `32.0*X` |  | System diagnostics - Minimum engine speed for vanos testing  ✓ |
| `c_acr_diag_ivvt_pos_ex_max` | constant | `0x70ADF` | `0x0ADF` | scalar | u8 le | `-0.375*X-60.0` |  | System diagnostics - Maximum exhaust vanos setpoint  ✓ |
| `c_acr_diag_ivvt_pos_ex_min` | constant | `0x70AE0` | `0x0AE0` | scalar | u8 le | `-0.375*X-60.0` |  | System diagnostics - Minimum exhaust vanos setpoint  ✓ |
| `c_acr_diag_ivvt_pos_in_max` | constant | `0x70AE1` | `0x0AE1` | scalar | u8 le | `0.375*X+60.0` |  | System diagnostics - Maximum intake vanos setpoint  ✓ |
| `c_acr_diag_ivvt_pos_in_min` | constant | `0x70AE2` | `0x0AE2` | scalar | u8 le | `0.375*X+60.0` |  | System diagnostics - Minimum exhaust vanos setpoint  ✓ |
| `c_acr_diag_ivvt_t_ex_max` | constant | `0x70AE3` | `0x0AE3` | scalar | u8 le | `-0.375*X-60.0` |  |   ✓ |
| `c_acr_diag_ivvt_t_ex_min` | constant | `0x70AE4` | `0x0AE4` | scalar | u8 le | `-0.375*X-60.0` |  |   ✓ |
| `c_acr_diag_ivvt_t_in_max` | constant | `0x70AE5` | `0x0AE5` | scalar | u8 le | `0.375*X+60.0` |  |   ✓ |
| `c_acr_diag_ivvt_t_in_min` | constant | `0x70AE6` | `0x0AE6` | scalar | u8 le | `0.375*X+60.0` |  |   ✓ |
| `c_acr_diag_ivvt_tgt_ex_max` | constant | `0x70AE7` | `0x0AE7` | scalar | u8 le | `-0.375*X-60.0` |  |   ✓ |
| `c_acr_diag_ivvt_tgt_ex_min` | constant | `0x70AE8` | `0x0AE8` | scalar | u8 le | `-0.375*X-60.0` |  |   ✓ |
| `c_acr_diag_ivvt_tgt_in_max` | constant | `0x70AE9` | `0x0AE9` | scalar | u8 le | `0.375*X+60.0` |  |   ✓ |
| `c_acr_diag_ivvt_tgt_in_min` | constant | `0x70AEA` | `0x0AEA` | scalar | u8 le | `0.375*X+60.0` |  |   ✓ |
| `c_acr_diag_ivvt_tgt_t_ex_max` | constant | `0x70AEB` | `0x0AEB` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_acr_diag_ivvt_tgt_t_ex_min` | constant | `0x70AEC` | `0x0AEC` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_acr_diag_ivvt_tgt_t_in_max` | constant | `0x70AED` | `0x0AED` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_acr_diag_ivvt_tgt_t_in_min` | constant | `0x70AEE` | `0x0AEE` | scalar | u8 le | `1.0*X` |  |   ✓ |
| `c_acr_diag_ivvt_toil_max` | constant | `0x70AEF` | `0x0AEF` | scalar | u8 le | `0.79607843*X-48.0` |  | System diagnostics - Maximum oil temperature for vanos testing  ✓ |
| `c_acr_diag_ivvt_toil_min` | constant | `0x70AF0` | `0x0AF0` | scalar | u8 le | `0.79607843*X-48.0` |  | System diagnostics - Minimum oil temperature for vanos testing  ✓ |
| `c_acr_diag_lshpwm_max` | constant | `0x70AF1` | `0x0AF1` | scalar | u8 le | `0.390625*X` |  | System diagnostics - Maximum lambda sensor heater duty cycle  ✓ |
| `c_acr_diag_lshpwm_min` | constant | `0x70AF2` | `0x0AF2` | scalar | u8 le | `0.390625*X` |  | System diagnostics - Minimum lambda sensor heater duty cycle  ✓ |
| `c_acr_diag_n_max` | constant | `0x70AF3` | `0x0AF3` | scalar | u8 le | `32.0*X` |  | System diagnostics - Maximum engine speed for system diagnostics  ✓ |
| `c_acr_diag_set_is_max` | constant | `0x70AF4` | `0x0AF4` | scalar | u8 le | `32.0*X` |  | System diagnostics - Maximum idle speed setpoint  ✓ |
| `c_acr_diag_set_is_min` | constant | `0x70AF5` | `0x0AF5` | scalar | u8 le | `32.0*X` |  | System diagnostics - Minimum idle speed setpoint  ✓ |
