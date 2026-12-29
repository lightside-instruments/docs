# powermod-tps54260

**5 V non-isolated DC/DC step-down module**

Lightside Instruments AS · Hardware 1.4 · Revision 0.2 · 30 December 2026

## Features

- 60 V DC maximum input
- 5 V nominal output, 2 A design target
- TPS54260 non-isolated buck
- 27 × 18 mm PCB body
- 28 underside terminal positions
- Converter enable connection

## Description

The powermod-tps54260 is an open-board regulator module for carrier PCB integration. Its underside has separate input and output terminal groups. The input and output share a common ground.

## Design data

| Parameter | Value |
| --- | --- |
| Converter topology | Non-isolated buck |
| Output | 5 V nominal, 2 A design target (10 W) |
| Dimensions (L × W × H) | 27.00 × 18.00 × 5.60 mm |
| Module PCB thickness | 1.60 mm nominal |
| Underside interface | LGA-style land pattern with 28 positions in two 2 × 7 groups |
| Terminal identification | A1–A14 at the input end, B1–B14 at the output end |
| Input voltage | 60 V DC tested maximum. Estimated startup 8.34 V, shutdown 7.37 V. |
| Assembled mechanical limits | Height tolerance, mass and coplanarity to be confirmed on the supplied lot |

## Pin Assignment Tables

Underside markings **J1 (input)** and **J2 (output)** correspond to **A1–A14** and **B1–B14**, respectively.

| Input group | Function | Output group | Function |
| --- | --- | --- | --- |
| A1 | EN — active high | B1 | NC |
| A2 | NC | B2 | NC |
| A3 | VIN — DC input | B3 | GND — output return |
| A4 | GND — input return | B4 | +5V — regulated output |
| A5 | VIN — DC input | B5 | GND — output return |
| A6 | GND — input return | B6 | +5V — regulated output |
| A7 | VIN — DC input | B7 | GND — output return |
| A8 | GND — input return | B8 | +5V — regulated output |
| A9 | VIN — DC input | B9 | GND — output return |
| A10 | GND — input return | B10 | +5V — regulated output |
| A11 | VIN — DC input | B11 | GND — output return |
| A12 | GND — input return | B12 | +5V — regulated output |
| A13 | VIN — DC input | B13 | GND — output return |
| A14 | GND — input return | B14 | +5V — regulated output |

NC means no connection on the module. Input and output grounds are common. See Input Voltage and Enable for A1 behavior.

<div class="page-break"></div>

## Mechanical specification and host land pattern

![Module top outline and side profile](datasheet-package.svg)

![Dimensioned module underside and recommended carrier land pattern](datasheet-lands.svg)

All dimensions are in millimetres. The module height is **5.60 mm**, as shown in the side view.

The module underside view looks directly at the terminals. The carrier top view looks down onto the PCB before the module is placed. The drawings show the same terminal identifiers and are mirrored left to right.

The drawn lands are **2.58 × 1.00 mm** nominal. Each column has seven centers at **2.00 mm** pitch. In the carrier top view, the X centers from the left body edge are **1.915, 6.085, 20.915, and 25.085 mm**. Y centers from the top body edge are **3, 5, 7, 9, 11, 13, and 15 mm**. This nominal carrier pattern aligns to the module terminal geometry. Verify pad overlap and seating against the actual terminal construction before releasing a carrier footprint.

## Module photographs

![Populated side](powermod-top.jpg)
![LGA terminal side (J1 input, J2 output)](powermod-underside.jpg)

<div class="page-break"></div>

## Input voltage and enable

The released circuit uses a **332 kΩ / 56.2 kΩ** input undervoltage-lockout divider and connects A1 to the TPS54260 EN pin through **0 Ω**. With A1 open, the nominal divider and TI’s typical EN currents give an estimated **8.34 V rising startup** and **7.37 V falling shutdown**. These are switching thresholds. Regulated 5 V operation under load still needs qualification.

**Maximum input voltage: 60 V DC.** The assembled module has been tested at 60 V DC.

| A1 condition, referenced to module GND | Behavior |
| --- | --- |
| Open or open-drain released | Automatic startup above the input UVLO threshold. |
| Pulled to GND, or held at 1.0 V or below | Converter disabled. |
| Controller EN threshold | 1.15 V minimum, 1.25 V typical, 1.36 V maximum. |
| External control | Use a ground-referenced open-drain pull-down. A driven high bypasses the input-divider UVLO. The controller’s EN absolute maximum for a directly driven pin is 5 V. |

Values are from the released circuit and the [TI TPS54260 datasheet](https://www.ti.com/lit/ds/symlink/tps54260.pdf), sections 6.1, 6.5 and 7.3.8. The startup and shutdown estimates use the typical 0.9 µA pull-up and 2.9 µA hysteresis currents.

**Output current target: 2 A at 5 V (10 W).** The continuous-current limit and derating over input voltage, temperature, and airflow remain to be characterized. The fitted 15 µH inductor has a 2 A heat-rating current and 2.3 A typical saturation current. Verify peak current, including switching ripple, and temperature rise on the assembled module. [Inductor specifications](https://www.digikey.com/en/products/detail/shenzhen-sunlord-electronics-co-ltd/SWPA5040S150MT/14119919)

## Assembly and handling

Place the module with the populated side up and the mating terminals down. Mark the input end and A1 in the tray and carrier drawings. Check orientation and seating on the first article.

| Assembly item | Requirement or verification |
| --- | --- |
| Terminals and seating | PCB land finish: ENIG (IPC/JEDEC J-STD-609 bare-board code b4). Verify coplanarity, underside clearance, and wetting. |
| Tray and pick-up | Use the approved ESD-safe tray with consistent module orientation. Confirm pocket fit, the flat nozzle contact area, and the pick-up coordinates. Supply measured assembled height and mass. |
| Stencil and paste | Confirm the carrier apertures, stencil thickness, paste alloy, and deposited volume with the assembler for the actual terminal finish and clearance. |
| Second reflow | Confirm an acceptable profile for the complete module, including its existing solder joints. Measure the profile at the carrier joints and verify that module components stay in place. |

**First-article placement.** At low placement speed, use **25–50 µm (1–2 mils) into the freshly printed paste** as a starting point, measured from the top of the paste to the terminal plane before reflow. Tune Z height or placement force for the actual paste deposit, terminal coplanarity, and underside clearance. Verify paste contact and check for squeeze-out on the first article. Measure post-reflow stand-off separately.

These assembly settings are pending qualification for PowerMod. Apply the approved placement, stencil, and process settings to the specific carrier and module lot.

## Contact

**Lightside Instruments AS** · Thorvald Meyers gate 34A · 0555 Oslo, Norway

[+47 483 56 281](tel:+4748356281) · [admin@lightside-instruments.com](mailto:admin@lightside-instruments.com) · [lightside-instruments.com](https://lightside-instruments.com/contacts/)
