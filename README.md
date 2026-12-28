# The Internet Coffee Machine

Control a Siemens EQ.6 series 300 coffee machine over NETCONF using a YANG model and a Raspberry Pi Zero.

## Things used in this project

### Hardware components

| Component | Quantity |
| --- | --- |
| Siemens EQ.6 series 300 | 1 |
| Replacement control board for the EQ.6 series 300 | 1 |
| Raspberry Pi Zero | 1 |

### Software apps and online services

- Linux
- netconfd

## Story

In 1990, John Romkey demonstrated the Internet Toaster. He used SNMP and a dedicated MIB to control a Sunbeam Deluxe Automatic Radiant Control toaster.

Can we do the same with a coffee machine using YANG and NETCONF?

We will replace the original control board in a Siemens EQ.6 series 300 with a compatible board of our own design. A Raspberry Pi Zero attached to the new board will run netconfd and control the coffee machine.

### Getting Started

TODO

### Replacing the control board

To reuse the original wiring harness, we need to match the outline of the Siemens board and the positions of the contacts and keying slots along its edges.

| Original control board | Cable connections before removal |
| --- | --- |
| ![Component side of the Siemens EQ.6 control board](images/20261007_131825.png) | ![Cables connected to the board inside the machine](images/20261007_130528.png) |

#### Tracing the original board

We started with the component-side photograph taken on 7 October 2026. The heatsink and the connectors hide part of the perimeter. We used dashed lines for those sections in the [PCB outline drawing](board-outline.pdf).

The [interactive overlay](board-outline.html) lets you switch the outline, pads, slots and holes on and off over the photograph. We identified **54 metallized contact pads, 11 fine keying slots and three larger holes** on the component side.

#### Matching the edge connectors

The pads along the upper edges appear to follow a 2.5 mm grid. Only some gaps between pads have a narrow slot for a key on the mating connector. We need to reproduce each slot in the correct position.

At the lower end of the board, the three contacts marked X12 occupy every other grid position. This gives a pitch of 5 mm and a distance of 10 mm between the centres of the first and last pads. The first drawing counted five grid intervals here. Correcting that to four changed the estimated board length from 195 mm to 186 mm.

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
2. Align the top and right edges of the original board with the printout. Compare the connector groups and the step beside the heatsink.
3. Use the 3× views on page 2 to check the pad and slot pattern. The group labels refer to the drawing. X12 is group R9.

The 50 mm line checks the printer scale only. Before fabrication, measure the original PCB, check the solder side and verify the hole and slot dimensions. The [drawing generator](board-outline.py) contains the dimensions and contact patterns used for this first fit check.

### Defining the coffee machine in YANG

TODO

### Implementing the YANG model in netconfd

TODO

### Example 1 - Reading the machine status over NETCONF

TODO

### Example 2 - Brewing a cup of coffee over NETCONF

TODO

## Schematics

TODO

## Code

TODO
