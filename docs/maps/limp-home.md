# Limp Home

19 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_n_sp_is_lih` | constant | `0x707BC` | `0x07BC` | scalar | u16 le | `1.0*X` |  |   ✓ |
| `c_pvs_grd_lih_max` | constant | `0x707FE` | `0x07FE` | scalar | u16 le | `0.0018310547*X` |  |   ✓ |
| `c_tps_sp_lih_dif_hys` | constant | `0x70998` | `0x0998` | scalar | u16 le | `0.0072941464*X` |  | Hysteresis for detection of direction change  ✓ |
| `c_n_max_etc_lih` | constant | `0x70BFA` | `0x0BFA` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_max_mtc_lih_thd_mon2` | constant | `0x70C08` | `0x0C08` | scalar | u8 le | `32.0*X` |  | Engine speed threshold for the detection of a fault in the engine speed limitation  ✓ |
| `c_t_dyw_tps_lih_chk` | constant | `0x70C92` | `0x0C92` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_t_max_tps_lih_chk` | constant | `0x70CA7` | `0x0CA7` | scalar | u8 le | `0.005*X` |  |   ✓ |
| `c_v_tps_ad_win_lih` | constant | `0x70D7B` | `0x0D7B` | scalar | u8 le | `0.009765625*X` |  |   ✓ |
| `c_v_tps_lih_chk_hys` | constant | `0x70D7C` | `0x0D7C` | scalar | u8 le | `0.0048828125*X` |  |   ✓ |
| `c_v_tps_sp_lih_1` | constant | `0x70D7F` | `0x0D7F` | scalar | u8 le | `0.01953125*X` |  |   ✓ |
| `c_v_tps_sp_lih_2` | constant | `0x70D80` | `0x0D80` | scalar | u8 le | `0.01953125*X` |  |   ✓ |
| `c_v_tps_1_lih_mon` | constant | `0x712D6` | `0x12D6` | scalar | u16 le | `0.0048828125*X` |  |   ✓ |
| `c_v_tps_2_lih_mon` | constant | `0x712D8` | `0x12D8` | scalar | u16 le | `0.0048828125*X` |  |   ✓ |
| `c_n_max_etc_lih_mon` | constant | `0x712F3` | `0x12F3` | scalar | u8 le | `32.0*X` |  |   ✓ |
| `c_n_max_mtc_lih_thd_mon` | constant | `0x712F4` | `0x12F4` | scalar | u8 le | `32.0*X` |  | Engine speed threshold for the detection of a fault in the engine speed limitation  ✓ |
| `c_pvs_lih_max_mon` | constant | `0x712F8` | `0x12F8` | scalar | u8 le | `0.390625*X` |  | Maximum pedal position in case of any accelerator pedal error  ✓ |
| `ip_mtcpwm_i_fac__tps_av_lih_dif` | table | `0x77C6E` | `0x7C6E` | 8 | u8 le | `0.031247059*X` | Y: `ldp_tps_av_lih_dif__mtcpwm_i_fac` | Limp home correction value for the throttle position controller I-share  ✓ |
| `ip_mtcpwm_add__tps_sp_lih_dif` | table | `0x7B4F4` | `0xB4F4` | 12 | u16 le | `0.0030517578*X-100.0` | Y: `ldp_tps_sp_lih_dif__mtcpwm_add` | TPS setpoint dependent feed forward value for the throttle position controller  ✓ |
| `ip_pvs_av_lih_max__n` | table | `0x7B6BA` | `0xB6BA` | 6 | u16 le | `0.0018310547*X` | Y: `ldp_n_32__pvs_av_lih_max` |   ✓ |
