# ECU pinout

MS43 harness connector: five modules, 134 pins. The pin data comes from BMW's WDS wiring documentation for the E46, component **A6000 (DME, MS43)** pin-assignment pages **[verified: transcribed, not measured]**. In the local WDS extract these are `wdsx/.data/info/E46_PA6000{E,F,J,K}.md`:

| WDS page | Applies to |
|---|---|
| `E46_PA6000E` | MS43, manual gearbox, up to 2001/09 (**base table below**) |
| `E46_PA6000F` | MS43, automatic, up to 2001/09 |
| `E46_PA6000J` | MS43, manual, from 2001/09 |
| `E46_PA6000K` | MS43, automatic, from 2001/09 |

Where the other three pages differ from the base, the last column shows it. Machine-readable: [`data/pinout.json`](https://github.com/emdzej/ms43-wiki/blob/main/data/pinout.json).

**Type** is WDS's own column: `E` input (Eingang), `A` output (Ausgang), `E/A` bidirectional, `M` ground. It's copied verbatim and isn't always consistent: injector, coil and valve outputs are marked `E`, and some sensor inputs are marked `A`. Treat the signal name as authoritative, not the type.

::: warning Known WDS inconsistencies
- X60002/7 is labelled *heater behind catalytic converter*, but WDS says it connects to the *sensor 1 in front of* the converter. Pins 1/13 (pre-cat heaters) and 19 (post-cat heater 2) make post-cat heater 1 the likely reading **[inferred]**.
- X60005/1 and /3 (coils 3 and 1) are swapped on the automatic-from-2001/09 page only. That's probably a documentation error **[inferred]**.
- No WDS page names the C167 port or peripheral behind each pin. None is given here.
:::

## X60001: module 1 (9 pins, supply)

<!-- GEN:pins_X60001 -->

## X60002: module 2 (24 pins, lambda / main relay)

<!-- GEN:pins_X60002 -->

## X60003: module 3 (52 pins, engine)

<!-- GEN:pins_X60003 -->

## X60004: module 4 (40 pins, vehicle)

<!-- GEN:pins_X60004 -->

The K-line is X60004/32 (*Data link TXD*), which runs to the diagnostic connector. Bench power and K-line for bootmode use X60001/7, X60004/26, X60001/4 and X60004/32. See [Hardware](/hardware#connectors).

## X60005: module 5 (9 pins, ignition)

<!-- GEN:pins_X60005 -->
