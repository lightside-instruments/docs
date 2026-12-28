# The Internet Coffee Machine

Manage a Siemens EQ.6 series 300 over NETCONF using a Raspberry Pi Zero and a YANG model.

## Things used in this project

### Hardware components

| Component | Quantity |
| --- | --- |
| Siemens EQ.6 series 300 | 1 |
| [coffeemachine4pi](https://github.com/lightside-instruments/ice4pi/tree/coffeemachine4pi) replacement control board (in development) | 1 |
| Raspberry Pi Zero | 1 |

### Software

- Linux
- netconfd

## Story

In 1990, John Romkey demonstrated the Internet Toaster. He used SNMP and a dedicated MIB to control a Sunbeam Deluxe Automatic Radiant Control toaster.

Can we do the same with a coffee machine using YANG and NETCONF?

We will replace the original control board in a Siemens EQ.6 series 300 with a compatible board of our own design. A Raspberry Pi Zero attached to the new board will run netconfd and control the coffee machine.

### Getting Started

**Keep the machine unplugged for the checks in this guide.** The [HW06/HW07 circuit notes](https://de.scribd.com/document/875482810/Schaltungsunterlagen-EQ6-Serie-CH05) warn that the original board has no galvanic isolation from the 230 V supply. Its logic ground and service connector can be at mains potential. Do not connect the Pi, a USB cable or grounded test equipment directly to it.

First record the full E-Nr. including the suffix after the slash and the FD code from the machine’s rating plate. Then compare the controller label with ours. The [replacement parts listing](https://www.juraprofi.de/Siemens-Ersatzteile/Siemens-EQ-Serie/Elektronik-und-Sensoren/Steuerungsmodul-SW24-HW07-fuer-Siemens-EQ-6::15437.html) shows why the hardware and software revisions alone cannot identify a compatible spare.

| Where to look | Our machine |
| --- | --- |
| Controller housing | E.G.O. TE(S)60 Mainboard · HW 07 · SW 24 |
| PCB beside relay K1 and capacitor C26 | `5650 000116771` |
| Appliance rating plate | E-Nr. and FD still to be recorded |

### Replacing the control board

To reuse the original wiring harness, we need to match the outline of the Siemens board and the positions of the contacts and keying slots along its edges.

| Original control board | Cable connections before removal |
| --- | --- |
| ![Component side of the Siemens EQ.6 control board](images/20261007_131825.png) | ![Cables connected to the board inside the machine](images/20261007_130528.png) |

#### Tracing the original board

We started with the component-side photograph taken on 7 October 2026. The heatsink and the connectors hide part of the perimeter. We used dashed lines for those sections in the [PCB outline drawing](board-outline.pdf).

Open the [interactive overlay](board-outline.html) and toggle the labels to match each connector to the board markings. We identified **54 metallized contact pads, 11 fine keying slots and three larger holes** on the component side.

#### Matching the edge connectors

The pads along the upper edges appear to follow a 2.5 mm grid. Only some gaps between pads have a narrow slot for a key on the mating connector. We need to reproduce each slot in the correct position.

At the lower end of the board, the three contacts marked X12 occupy every other grid position. This gives a pitch of 5 mm and a distance of 10 mm between the centres of the first and last pads. We used this span to estimate the scale at the lower end of the photograph.

The pattern is consistent with RAST 2.5. See the example PCB layout on [page 3 of the Lumberg 3510 data sheet](https://downloads.lumberg.com/datenblaetter/en/3510.pdf#page=3). We have yet to confirm the connector type or measure the board.

| Feature | Estimated dimension |
| --- | ---: |
| PCB length × maximum width | 186 × 60 mm |
| Contact pitch | 2.5 mm |
| X12 contact pitch | 5 mm |
| Metallized pad width × length | 1.5 × 6 mm |
| Keying slot width × depth | 0.7 × 5.3 mm |
| Hole in each contact pad | Ø 0.9 mm |
| Hole near the upper corner | Ø 3.2 mm |
| Two holes between the X12 pads | Ø 2.6 mm each |

#### Checking the fit

1. Print page 1 of the [drawing](board-outline.pdf) on A4 at 100% scale. Check that the reference line measures 50 mm.
2. Align the top and right edges of the original board with the printout. Compare the connectors and the step beside the heatsink.
3. Use the 3× views on page 2 to check the pad and slot pattern.

The 50 mm line checks the printer scale only. For a second check near the top of the board, locate the Renesas processor. Its [52-pin package](https://www.renesas.com/en/document/dst/r8c24-r8c25-group-datasheet?r=1053561#page=53) has 13 leads on each side. At 0.65 mm pitch, the first and last lead centres on one side span 12 × 0.65 = **7.8 mm**. Compare that span on the original photograph with the local pad spacing. Perspective makes the scale vary along the board.

Before fabrication, measure the original PCB, check the solder side and verify the hole and slot dimensions. The [drawing generator](board-outline.py) contains the dimensions and contact patterns used for this first fit check.

#### The replacement board

We used the estimated dimensions to lay out [coffeemachine4pi-0.1 in KiCad](https://github.com/lightside-instruments/ice4pi/tree/coffeemachine4pi). The board is rotated 90° clockwise from the photograph above. Look for X15 on the right edge and the Raspberry Pi Zero outline beside it.

[![3D view of coffeemachine4pi-0.1 showing the edge contacts and Raspberry Pi Zero outline](images/coffeemachine4pi-0.1.png)](models/coffeemachine4pi-0.1.glb)

[Download the 3D model (GLB)](models/coffeemachine4pi-0.1.glb) to inspect the slots and the header on the underside. This revision is for mechanical fit checks only. The harness connections are unwired. Do not power the board.

### Reading the wiring diagram

Use the X numbers printed on the component side. At the upper right, **X5** has two pads. Skip one empty position to reach the six pads of **X1**.

Read the top edge from left to right and each side from top to bottom. The counts refer to visible metal contacts, including contacts that may be unused. The functions come from the [HW06/HW07 external wiring diagram](https://de.scribd.com/document/875482810/Schaltungsunterlagen-EQ6-Serie-CH05) and still need confirmation on our machine.

| Connector | Contacts | Connection and reported function |
| --- | ---: | --- |
| X15 | 4 | Programming interface |
| X2 | 3 | Service interface |
| X19 | 3 | External supply for programming |
| X9 | 5 | Brew group drive motor, service door switch and drip tray presence switch |
| X14 | 2 | Coffee outlet lighting |
| X21? | 2 | Microswitch for ground coffee detection |
| X5 | 2 | On/off pushbutton |
| X1 | 6 | Front panel controls and display |
| X16 | 4 | Ceramic valve motor and valve position feedback |
| X4 | 3 | Upper and lower brew group position switches |
| X6 | 5 | Water temperature sensors at two points on the flow-through heater |
| X8 | 3 | Flowmeter for water volume |
| X11 | 4 | Two reed switches for an empty or missing water tank |
| X22 | 3 | Capacitive drip tray level sensor |
| X10 | 2 | Water pump |
| X12 | 3 | Grinder motor |
| X13 | 4 | Mains input and flow-through heater |
| X17 | 1 | Protective earth (PE) |

The 16 edge connectors account for **54 pads**. At the bottom, X17 is the single tab beside the four-contact X13 plug. The marking beside the heatsink is partly hidden, so X21 is provisional. See [page 2 of the contact map](board-outline.pdf#page=2) for the keying slots. The [HW07 comparison](https://saeco-support-forum.de/threads/schaltungsunterlagen-siemens-eq6-serie.61487/#post-397093) and [X10 wiring correction](https://saeco-support-forum.de/threads/schaltungsunterlagen-siemens-eq6-serie.61487/#post-431251) explain which revisions apply.

**Two connections monitor the drip tray.** X9 reports whether the tray is fitted. X22 senses its fill level. An empty tray can still be present. Similarly, X9 drives the brew group while X4 reports its position.

This table identifies connector functions only. The contact counts do not establish pin numbers, polarity or a safe electrical interface.

### Defining the coffee machine in YANG

> We are not going to use RPCs. We are going to use a purely transactional management. In other words every intended change of intent state happens through `<commit/>` of alternative configuration.

The YANG module describes the configuration we want the machine to apply and the operational state we can observe. It defines no coffee-machine RPCs or actions. We use the standard [NETCONF candidate configuration capability](https://www.rfc-editor.org/rfc/rfc6241.html#section-8.3) for all changes.

| What we want to do | How we do it |
| --- | --- |
| Prepare an alternative configuration | Use `<edit-config>` with `<candidate/>` as the target. |
| Review the proposed change | Use `<get-config>` to compare the candidate with `<running/>`. |
| Abandon the proposal | Use `<discard-changes/>`. The machine continues with the current configuration. |
| Change the intent | Use `<commit/>` to apply the complete candidate configuration atomically. |
| Observe the result | Use `<get/>` to read the machine’s operational state. |

### Implementing the YANG model in netconfd

The client stages the changes in the candidate datastore. Editing or validating the candidate must have no effect on the grinder, pump or heater. Direct writes to the running configuration must be disabled for this interface.

If the commit fails, the running configuration stays unchanged. After a successful commit, the controller works towards the committed intent subject to local safety interlocks. A successful commit confirms the configuration change. The machine reports the progress and outcome of the physical process separately.

We will test this behaviour with simulated inputs before connecting hardware. The replacement design must keep the Pi and its accessible ports isolated from mains circuitry.

### Example 1 - Reading the machine status over NETCONF

**Planned test** — Simulate an empty tray in place, then remove it. Read the tray presence and fill level with [`<get/>`](https://www.rfc-editor.org/rfc/rfc6241.html#section-7.7). These are independent observations from X9 and X22. Model both as [read-only state](https://www.rfc-editor.org/rfc/rfc7950.html#section-7.21.1) with `config false`. Neither should appear in `<get-config>`.

### Example 2 - Brewing a cup of coffee over NETCONF

**Planned test** — Start with an idle simulator and all interlocks satisfied.

1. Prepare a candidate configuration expressing the intent to make one cup at the selected volume. Verify that the simulator remains idle.
2. Discard the changes and verify that the running configuration and the machine are unchanged.
3. Prepare the same alternative configuration again and send `<commit/>`. Follow the cycle with `<get/>`.
4. Commit the unchanged configuration again. Verify that the simulator does not make a second cup.

The model still needs a way to distinguish the intent to make another identical cup from a repeated commit of the same intent.

## Schematics

WolleP’s [EQ.6 circuit drawings](https://saeco-support-forum.de/threads/schaltungsunterlagen-siemens-eq6-serie.61487/) cover HW06 and HW07. **CH06** identifies a revision of the drawings. **HW07** identifies our hardware. Read the [CH06 corrections](https://saeco-support-forum.de/threads/schaltungsunterlagen-siemens-eq6-serie.61487/#post-434047) before using the older CH05 drawing. They cover Q11 and the [AO4629 MOSFETs](https://www.aosmd.com/sites/default/files/res/datasheets/AO4629.pdf#page=1) at IC3 and IC4. For relay K1, compare the [Hongfa HF3FA footprint](https://source.hongfa.com/Uploads/Product/PDF/HF3FA_HF3FA-T_en.pdf#page=2) with the board.

## Code

Run `python3 board-outline.py` in the guide directory to regenerate the drawing and the contact positions in the overlay. The [script](board-outline.py) uses Python 3.10 or later, Inkscape and `pdfunite` from Poppler.
