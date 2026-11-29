# DISA

6 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_n_hys_vim` | constant | `0x707A4` | `0x07A4` | scalar | u16 le | `1.0*X` |  | Engine speed hysteresis to determine variable intake manifold state  ✓ |
| `c_maf_hys_vim` | constant | `0x70BC8` | `0x0BC8` | scalar | u8 le | `5.4470588*X` |  | Engine load hysteresis for DISA switching  ✓ |
| `c_tco_min_vim` | constant | `0x70D0D` | `0x0D0D` | scalar | u8 le | `0.75*X-48.0` |  | Minimum coolant temperature for DISA activation  ✓ |
| `id_vim_fl__n_vim` | table | `0x75F59` | `0x5F59` | 8 | u8 le | `1.0*X` | Y: `ldpm_n_vim_1` | Variable intake manifold activation setpoints at full load  ✓ |
| `id_vim_pl__n_vim__maf` | table | `0x75F61` | `0x5F61` | 8 × 6 | u8 le | `1.0*X` | X: `ldp_maf__vim_pl`, Y: `ldpm_n_vim_1` | Variable intake manifold activation setpoints at part load  ✓ |
| `ip_n_vim_tia__tia` | table | `0x7B680` | `0xB680` | 8 | u16 le | `1.0*X-1024.0` | Y: `ldp_tia__n_vim_tia` | Intake air temp correction of variable intake manifold activation  ✓ |
