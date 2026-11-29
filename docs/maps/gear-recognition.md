# Gear Recognition

3 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_gr_rax_sp` | constant | `0x706A2` | `0x06A2` | scalar | u16 le | `X*0.003906` |  | Rear differential gear ratio. (Does not seem to be used in the code)  ✓ |
| `c_crlc_fac_gr` | constant | `0x70B30` | `0x0B30` | scalar | u8 le | `0.00390625*X` |  | Correlation constant for adaptation of the rear axle ratio  ✓ |
| `id_gear__n_vs_cru` | table | `0x75970` | `0x5970` | 6 | u8 le | `1.0*X` | Y: `ldp_n_vs_cru__gear` | Definition table for the gearbox gears  ✓ |
