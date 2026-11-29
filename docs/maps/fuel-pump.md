# Fuel Pump

3 items from the 430069 XDF. [All categories](/maps/).

| Name | Kind | File | Cal | Size | Type | Scaling | Axes | Description  Code |
|---|---|---|---|---|---|---|---|---|---|
| `c_t_efp` | constant | `0x708A6` | `0x08A6` | scalar | u16 le | `0.1*X0000` |  | Time delay to shut-off the electric fuel pump relay after ignition key OFF  ✓ |
| `c_t_efp_prev` | constant | `0x70C94` | `0x0C94` | scalar | u8 le | `0.1*X000` |  | On-time for elctrical fuel pump after reset with engine stopped  ✓ |
| `c_tout_efp_crash` | constant | `0x70D60` | `0x0D60` | scalar | u8 le | `200.0*X` |  | Timeout before shutting off the electric fuel pump relay after a crash  ✓ |
