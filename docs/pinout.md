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

| Pin | Type | Signal | Connects to | Variant differences |
|---|---|---|---|---|
| 1 | A | Terminal 15 | Relay, fuel injectors |  |
| 2 | – | Not used | – |  |
| 3 | – | Not used | – |  |
| 4 | M | Ground | Ground point | **automatic:** [M] Ground → Ground connector |
| 5 | M | Ground | Ground connector |  |
| 6 | M | Ground | Ground connector |  |
| 7 | E | Terminal 30 | B+ terminal |  |
| 8 | E | Voltage supply | Fuse carrier, engine electronics |  |
| 9 | – | Not used | – |  |

## X60002: module 2 (24 pins, lambda / main relay)

| Pin | Type | Signal | Connects to | Variant differences |
|---|---|---|---|---|
| 1 | E | Signal Oxygen sensor heater in front of catalytic converter | Heated oxygen sensor 1 in front of catalytic converter |  |
| 2 | – | Not used | – |  |
| 3 | – | Not used | – | **automatic:** [A/E] Signal CAN bus low → Transmission control unit |
| 4 | – | Not used | – | **automatic:** [A/E] Signal CAN bus high → Transmission control unit |
| 5 | – | Not used | – |  |
| 6 | – | Not used | – | **automatic:** [A/E] Signal Data link TXD → Transmission control unit |
| 7 | E | Signal Oxygen sensor heater behind catalytic converter | Heated oxygen sensor 1 in front of catalytic converter |  |
| 8 | – | Not used | – |  |
| 9 | – | Not used | – |  |
| 10 | – | Not used | – |  |
| 11 | – | Not used | – |  |
| 12 | – | Not used | – |  |
| 13 | E | Signal Oxygen sensor heater in front of catalytic converter | Heated oxygen sensor 2 in front of catalytic converter |  |
| 14 | E | Signal Oxygen sensor before catalytic converter | Heated oxygen sensor 1 in front of catalytic converter |  |
| 15 | E | Signal Oxygen sensor before catalytic converter | Heated oxygen sensor 2 in front of catalytic converter |  |
| 16 | E | Signal Oxygen sensor after catalytic converter | Heated oxygen sensor 1 behind catalytic converter |  |
| 17 | – | Not used | – |  |
| 18 | E | Signal Oxygen sensor after catalytic converter | Heated oxygen sensor 2 behind catalytic converter |  |
| 19 | E | Signal Oxygen sensor heater behind catalytic converter | Heated oxygen sensor 2 behind catalytic converter |  |
| 20 | M | Ground Oxygen sensor before catalytic converter | Heated oxygen sensor 1 in front of catalytic converter |  |
| 21 | M | Ground Oxygen sensor before catalytic converter | Heated oxygen sensor 2 in front of catalytic converter |  |
| 22 | M | Ground Oxygen sensor after catalytic converter | Heated oxygen sensor 1 behind catalytic converter |  |
| 23 | E | Signal Activation, main relay | DME relay | **automatic, from 2001/09:** [A] Signal Activation, main relay → DME relay |
| 24 | M | Ground Oxygen sensor after catalytic converter | Heated oxygen sensor 2 behind catalytic converter |  |

## X60003: module 3 (52 pins, engine)

| Pin | Type | Signal | Connects to | Variant differences |
|---|---|---|---|---|
| 1 | E | Signal Air mass sensor | Hot-film mass air flow sensor |  |
| 2 | E | Signal Exhaust camshaft sensor 1 | Camshaft position sensor II |  |
| 3 | – | Not used | – |  |
| 4 | – | Not used | – |  |
| 5 | E | Signal Inlet camshaft sensor 1 | Camshaft position sensor I |  |
| 6 | – | Not used | – |  |
| 7 | A | Voltage supply Electric throttle actuator | Electric throttle actuator |  |
| 8 | E | Signal Crankshaft position sensor | Crankshaft position sensor |  |
| 9 | – | Not used | – |  |
| 10 | E | Signal Electric throttle actuator | Electric throttle actuator |  |
| 11 | – | Not used | – |  |
| 12 | – | Not used | – |  |
| 13 | – | Not used | – |  |
| 14 | – | Not used | – |  |
| 15 | M | Ground Exhaust camshaft sensor 1 | Camshaft position sensor II |  |
| 16 | – | Not used | – |  |
| 17 | M | Ground Air mass sensor | Hot-film mass air flow sensor |  |
| 18 | M | Ground Inlet camshaft sensor 1 | Camshaft position sensor I |  |
| 19 | E | Signal Electric throttle actuator | Electric throttle actuator |  |
| 20 | M | Ground Electric throttle actuator | Electric throttle actuator |  |
| 21 | E | Ground Crankshaft position sensor | Crankshaft position sensor |  |
| 22 | A | Signal Intake air temperature | Intake air temperature sensor |  |
| 23 | M | Ground Intake air temperature | Intake air temperature sensor |  |
| 24 | A | Signal Coolant temperature | Engine coolant temperature sensor |  |
| 25 | M | Ground Coolant temperature | Engine coolant temperature sensor |  |
| 26 | – | Not used | – |  |
| 27 | A | Signal Engine oil temperature | Oil temperature sensor |  |
| 28 | M | Ground Engine oil temperature | Oil temperature sensor |  |
| 29 | A | Signal Knock sensor | Knock sensor |  |
| 30 | A | Signal Knock sensor | Knock sensor |  |
| 31 | A | Signal Knock sensor | Knock sensor |  |
| 32 | A | Signal Knock sensor | Knock sensor |  |
| 33 | E | Signal Cyl. 1 fuel injection valve | Cyl. 1 fuel injection valve |  |
| 34 | E | Signal Cyl. 2 fuel injection valve | Cyl. 2 fuel injection valve |  |
| 35 | E | Signal Cyl. 3 fuel injection valve | Cyl. 3 fuel injection valve |  |
| 36 | E | Signal Cyl. 4 fuel injection valve | Cyl. 4 fuel injection valve |  |
| 37 | E | Signal Cyl. 5 fuel injection valve | Cyl. 5 fuel injection valve |  |
| 38 | E | Signal Cyl. 6 fuel injection valve | Cyl. 6 fuel injection valve |  |
| 39 | – | Not used | – |  |
| 40 | E | Signal VANOS inlet valve | VANOS inlet valve |  |
| 41 | E | Signal VANOS outlet valve | VANOS outlet valve |  |
| 42 | E | Signal Evaporative emission valve | Evaporative emission valve |  |
| 43 | E | Signal Electric throttle actuator | Electric throttle actuator |  |
| 44 | E | Signal Electric throttle actuator | Electric throttle actuator |  |
| 45 | E | Signal Characteristic map cooling | Thermostat, characteristic map cooling |  |
| 46 | E | Signal Close idle speed control valve | Idle speed control valve |  |
| 47 | E | Signal Open idle speed control valve | Idle speed control valve |  |
| 48 | M | Signal Shield, knock sensor | Shield, knock sensor |  |
| 49 | E | Signal Valve, individual control intake system | Valve, individual control intake system |  |
| 50 | – | Not used | – |  |
| 51 | – | Not used | – | **from 2001/09:** [A] Activation, heating for fuel tank leak diagnosis module USA only → Diagnostic module, fuel tank leakage |
| 52 | E | Signal Secondary air injection pump valve | Secondary air injection pump valve |  |

## X60004: module 4 (40 pins, vehicle)

| Pin | Type | Signal | Connects to | Variant differences |
|---|---|---|---|---|
| 1 | – | Not used | – |  |
| 2 | – | Not used | – |  |
| 3 | E | Signal Secondary air injection pump | Secondary air injection pump relay |  |
| 4 | E | Signal Electric fan | Electric fan |  |
| 5 | – | Not used | – |  |
| 6 | – | Not used | – |  |
| 7 | M | Ground Pedal-position sensor | Pedal-position sensor |  |
| 8 | E | Signal Pedal-position sensor | Pedal-position sensor |  |
| 9 | A | Voltage supply Pedal-position sensor | Pedal-position sensor |  |
| 10 | E | Signal Fuel pump relay 1 | Fuel pump relay 1 |  |
| 11 | – | Not used | – |  |
| 12 | M | Ground Pedal-position sensor | Pedal-position sensor |  |
| 13 | E | Signal Pedal-position sensor | Pedal-position sensor |  |
| 14 | A | Voltage supply Pedal-position sensor | Pedal-position sensor |  |
| 15 | – | Not used | – |  |
| 16 | – | Not used | – |  |
| 17 | A | Speed signal | Data link connector |  |
| 18 | A | Signal Valve, exhaust flap M54 3.0 l only | Valve, exhaust flap |  |
| 19 | – | Not used | – |  |
| 20 | A | Signal Diagnostic module, fuel tank leakage | Diagnostic module, fuel tank leakage | **from 2001/09:** [A] Activation, valve for fuel tank leak diagnosis module USA only → Diagnostic module, fuel tank leakage |
| 21 | – | Not used | – |  |
| 22 | E | Signal Processed wheel speed, rear right | ABS/ASC unit ABS/DSC unit |  |
| 23 | A | Signal Clutch pedal position switch | Clutch pedal position switch | **automatic:** Not used |
| 24 | E | Signal Brake light switch | Light switching center control unit |  |
| 25 | – | Not used | – |  |
| 26 | E | Terminal 15 | Fuse F29 |  |
| 27 | E | Data link MFL | Volute spring |  |
| 28 | E | Signal Brake light switch | Brake light switch |  |
| 29 | E | Signal Relay, A/C compressor | Relay, A/C compressor |  |
| 30 | A | Signal Diagnostic module, fuel tank leakage | Diagnostic module, fuel tank leakage | **from 2001/09:** [A] Activation, pump for fuel tank leak diagnosis module USA only → Diagnostic module, fuel tank leakage |
| 31 | – | Not used | – |  |
| 32 | E/A | Signal Data link TXD | Data link connector |  |
| 33 | E | Electronic vehicle immobilization | Electronic immobilizer control unit |  |
| 34 | – | Not used | – |  |
| 35 | – | Not used | – |  |
| 36 | E/A | Signal CAN bus high | Connector, CAN bus |  |
| 37 | E/A | Signal CAN bus low | Connector, CAN bus |  |
| 38 | M | Ground Coolant outlet temperature | Temperature sensor |  |
| 39 | A | Signal Coolant outlet temperature | Temperature sensor |  |
| 40 | – | Not used | – |  |

The K-line is X60004/32 (*Data link TXD*), which runs to the diagnostic connector. Bench power and K-line for bootmode use X60001/7, X60004/26, X60001/4 and X60004/32. See [Hardware](/hardware#connectors).

## X60005: module 5 (9 pins, ignition)

| Pin | Type | Signal | Connects to | Variant differences |
|---|---|---|---|---|
| 1 | E | Signal Ignition coil 3 | Ignition coil 3 | **automatic, from 2001/09:** [E] Signal Ignition coil 1 → Ignition coil 1 |
| 2 | E | Signal Ignition coil 2 | Ignition coil 2 |  |
| 3 | E | Signal Ignition coil 1 | Ignition coil 1 | **automatic, from 2001/09:** [E] Signal Ignition coil 3 → Ignition coil 3 |
| 4 | – | Not used | – |  |
| 5 | M | Ground | Ground connector |  |
| 6 | – | Not used | – |  |
| 7 | E | Signal Ignition coil 6 | Ignition coil 6 |  |
| 8 | E | Signal Ignition coil 5 | Ignition coil 5 |  |
| 9 | E | Signal Ignition coil 4 | Ignition coil 4 |  |
