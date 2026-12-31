# UART board

| Revision | KiCad project | Schematic | Status | Firmware support |
| :--- | :--- | :--- | :--- | :--- |
| 1.0 | [`rev1.0/`](rev1.0/) | [PDF](rev1.0/OpenHVAC.pdf) | Built | Yes |
| 1.1 | [`rev1.1/`](rev1.1/) | [PDF](rev1.1/OpenHVAC_UART.pdf) | Designed, not built | Not yet |

**Building your own? Copy Rev 1.0, not 1.1.**

<!-- PHOTO P2: ../../docs/images/p2-board-front.jpg - UART board Rev 1.0, front - 1 connector, 2 antenna socket, 3 LED -->

## Connector

A 5-pin JST PA connector (2.0 mm), the same on both revisions. The order is that of Mitsubishi's CN105:

| Pin | Signal |
| :--- | :--- |
| 1 | `VIN`, power from the unit |
| 2 | `GND` |
| 3 | not connected |
| 4 | adapter `RX`, from the unit's TX |
| 5 | adapter `TX`, to the unit's RX |

> [!WARNING]
> **Only CN105 takes a straight cable.** Daikin, Midea and Panasonic ports use another order, so the cable must connect signal to
> signal, not pin 1 to pin 1. On a Daikin S21 port a straight cable swaps power and ground. Take the unit's order from the
> [wiring page](https://linkerlabs.github.io/openhvac/#wiring) and measure the voltages before connecting.

## Rev 1.0

- `RX` is `GPIO16`, `TX` is `GPIO17`, LED `GPIO2`, 3.3 V rail sense `GPIO33`.
- Level shifting is discrete and does not invert, with separate circuits for each direction: `TX` is two 2N7002 stages with a
  3.3 V pull-up, `RX` is a series resistor and a BAV99 clamp. It is not a bidirectional shifter.
- **Fit 100k for R17.** The firmware expects a 100k/100k rail-sense divider; the schematic is right, the PCB file (`OpenHVAC.kicad_pcb`) still
  labels it 150k. Check a parts list made from the PCB.

## Rev 1.1

- `RX` and `TX` are single-transistor stages, so **both lines are inverted** compared with Rev 1.0.
- Different pins: input voltage sense `IO32`, rail sense `IO34`, LED `IO13`.

Case: [`case/`](case/). Flashing: [`docs/flashing.md`](../../docs/flashing.md).
