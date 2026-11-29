# CAN

22 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_t_dly_fuc_can_off` | constant | `0x70884` | `0x0884` | scalar | u8 le | `0.1*X` |  | Delay time with which check fuel filler cap light is switched off  ⚠ |
| `c_t_dly_fuc_can_on` | constant | `0x70886` | `0x0886` | scalar | u8 le | `0.1*X` |  | Delay time with which check fuel filler cap light is switched on  ⚠ |
| `c_t_tco_can_ast` | constant | `0x7090C` | `0x090C` | scalar | u16 le | `0.1*X` |  | Time delay before transmitting the coolant temperature to the CAN  ✓ |
| `c_tqi_amt_can_lgrd_neg_diag` | constant | `0x709B4` | `0x09B4` | scalar | u16 le | `0.0015258789*X` |  |   ✓ |
| `c_tqi_amt_can_lgrd_pos_diag` | constant | `0x709B6` | `0x09B6` | scalar | u16 le | `0.0015258789*X` |  |   ✓ |
| `c_tqi_can_lgrd_diag` | constant | `0x709BC` | `0x09BC` | scalar | u16 le | `0.0015259022*X` |  |   ✓ |
| `c_amt_1_cycnr_max` | constant | `0x70AF8` | `0x0AF8` | scalar | u8 le | `1.0*X` |  | Maximum number of missing SSG1 messages for error debounce counter increment  ✓ |
| `c_asr_1_cycnr_max` | constant | `0x70AF9` | `0x0AF9` | scalar | u8 le | `1.0*X` |  | Maximum number of missing ASC1 messages for error debounce counter increment  ✓ |
| `c_asr_3_cycnr_max` | constant | `0x70AFA` | `0x0AFA` | scalar | u8 le | `1.0*X` |  | Maximum number of missing ASC3 messages for error debounce counter increment  ✓ |
| `c_etcu_1_cycnr_max` | constant | `0x70B4E` | `0x0B4E` | scalar | u8 le | `1.0*X` |  | Maximum number of missing EGS1 messages for error debounce counter increment  ✓ |
| `c_icl_2_cycnr_max` | constant | `0x70B96` | `0x0B96` | scalar | u8 le | `1.0*X` |  | Maximum number of missing INSTR2 messages for error debounce counter increment  ✓ |
| `c_icl_3_cycnr_max` | constant | `0x70B97` | `0x0B97` | scalar | u8 le | `1.0*X` |  | Maximum number of missing INSTR3 messages for error debounce counter increment  ✓ |
| `c_pste_1_cycnr_max` | constant | `0x70C3D` | `0x0C3D` | scalar | u8 le | `1.0*X` |  | Maximum number of missing LWS1 messages for error debounce counter increment  ✓ |
| `c_t_min_can_diag` | constant | `0x70CA9` | `0x0CA9` | scalar | u8 le | `10.0*X` |  | Time delay before starting CAN message timeout diagnosis  ✓ |
| `c_tps_can_diag` | constant | `0x70D63` | `0x0D63` | scalar | u8 le | `0.390625*X` |  |   ✓ |
| `c_tq_conv_can` | constant | `0x70D67` | `0x0D67` | scalar | u8 le | `0.390625*X` |  |   ✓ |
| `c_tqi_amt_can_es` | constant | `0x70D68` | `0x0D68` | scalar | u8 le | `0.390625*X` |  |   ✓ |
| `c_vb_min_can_diag` | constant | `0x70D88` | `0x0D88` | scalar | u8 le | `0.10196078*X` |  | Minimum battery voltage for CAN message timeout diagnosis  ✓ |
| `c_vs_fuc_can_min` | constant | `0x70DC7` | `0x0DC7` | scalar | u8 le | `1.0*X` |  | Minimum vehicle speed for sending fuel consumption data over the CAN-bus  ✓ |
| `c_can_vb_min_diag_mon` | constant | `0x712F0` | `0x12F0` | scalar | u8 le | `0.10196078*X` |  | Threshold of battery voltage for CAN diagnosis  ✓ |
| `c_tqi_amt_can_es_mon` | constant | `0x71307` | `0x1307` | scalar | u8 le | `0.390625*X` |  |   ✓ |
| `ip_fco_map_cor__pq_main_col` | table | `0x7A2C4` | `0xA2C4` | 6 | u16 le | `0.0029723203*X` | Y: `ldp_pq_main_col__fco_map_cor` | Fuel consumption guage correction factor  ✓ |
