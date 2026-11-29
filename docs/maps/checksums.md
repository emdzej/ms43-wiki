# Checksums

4 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `lc_swi_cal_mon_cks` | constant | `0x70E07` | `0x0E07` | scalar | u8 le | `1.0*X` |  | Configuration switch for the calibration monitoring checksum check. Set to 165 to disable calibration monitor checksums  ✓ |
| `cal_mon_cks_1` | constant | `0x72FFC` | `0x2FFC` | scalar | u16 le | `X` |  | Part 1 of the additive checksum for the calibration monitor values  ✓ |
| `cal_mon_cks_2` | constant | `0x72FFE` | `0x2FFE` | scalar | u16 le | `X` |  | Part 2 of the additive checksum for the calibration monitor values  ✓ |
| `cal_cks` | constant | `0x73FE0` | `0x3FE0` | scalar | u16 le | `X` |  | CRC16 checksum for the calibration section  ✓ |
