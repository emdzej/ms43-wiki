# Sensor Definitions

10 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `id_maf_tab__v_maf` | table | `0x70EC6` | `0x0EC6` | 256 | u16 le | `0.015625*X` |  | MAF sensor definition. 256x1  ptr |
| `id_maf_tab__v_maf_1__v_maf_2` | table | `0x70EC6` | `0x0EC6` | 16 × 16 | u16 le | `0.015625*X` | X: `ldp_id_maf_tab_2`, Y: `ldp_id_maf_tab_1` | MAF sensor definition. 16x16  ptr |
| `id_saf_tab__v_saf` | table | `0x70EC6` | `0x0EC6` | 256 | u16 le | `0.015625*X` |  | SAF sensor definition. 256x1  ptr |
| `id_saf_tab__v_saf_1__v_saf_2` | table | `0x710C6` | `0x10C6` | 16 × 16 | u16 le | `0.015625*X` | X: `ldp_v_saf_2`, Y: `ldp_v_saf_1` |   ptr |
| `ip_tco_raw__v_tco` | table | `0x78471` | `0x8471` | 16 | u8 le | `0.75*X-48.0` | Y: `ldp_v_tco__tco` | Coolant temperature sensor definition  ✓ |
| `ip_tia__v_tia` | table | `0x78FAE` | `0x8FAE` | 16 | u8 le | `0.75*X-48.0` | Y: `ldp_v_tia__tia` | Intake air temperature  sensor definition  ✓ |
| `ip_toil__v_toil` | table | `0x7902A` | `0x902A` | 16 | u8 le | `0.79607843*X-48.0` | Y: `ldp_v_toil__toil` | Oil temperature  sensor definition  ✓ |
| `ip_amp_raw_1__v_amp` | table | `0x79572` | `0x9572` | 8 | u16 le | `0.082921489*X` | Y: `ldp_v_amp__amp_raw_1` | Motorola barometric pressure sensor definition  ✓ |
| `ip_amp_raw_2__v_amp` | table | `0x79582` | `0x9582` | 8 | u16 le | `0.082921489*X` | Y: `ldp_v_amp__amp_raw_2` | Infineon barometric pressure sensor definition  ✓ |
| `ip_teg__v_teg` | table | `0x7C934` | `0xC934` | 16 | u16 le | `0.015625*X` | Y: `ldp_v_teg__ip_teg` | Exhaust gas temperature sensor definition  ✓ |
