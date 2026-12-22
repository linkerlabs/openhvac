# UART board

| Revision | KiCad project | Schematic | Status | Firmware support |
| :--- | :--- | :--- | :--- | :--- |
| 1.0 | [`rev1.0/`](rev1.0/) | [PDF](rev1.0/OpenHVAC.pdf) | Built | Yes |
| 1.1 | [`rev1.1/`](rev1.1/) | [PDF](rev1.1/OpenHVAC_UART.pdf) | Designed, not built | Not yet |

**Building your own? Copy Rev 1.0, not 1.1.**

## Rev 1.0

- `RX` is `GPIO16`, `TX` is `GPIO17`, LED `GPIO2`, 3.3 V rail sense `GPIO33`.
- Level shifting is discrete and does not invert, with separate circuits for each direction: `TX` is two 2N7002 stages with a
  3.3 V pull-up, `RX` is a series resistor and a BAV99 clamp. It is not a bidirectional shifter.
- **Fit 100k for R17.** The firmware expects a 100k/100k rail-sense divider; the schematic still shows 150k.

## Rev 1.1

- `RX` and `TX` are single-transistor stages, so **both lines are inverted** compared with Rev 1.0.
- Different pins: input voltage sense `IO32`, rail sense `IO34`, LED `IO13`.

Case: [`case/`](case/). Flashing: [`docs/flashing.md`](../../docs/flashing.md).
