# RS485 board

**Planned for a future release.** It is designed, not built.

| Revision | KiCad project | Schematic | Status | Firmware support |
| :--- | :--- | :--- | :--- | :--- |
| 1.1 | [`rev1.1/`](rev1.1/) | [PDF](rev1.1/OpenHVAC_RS485.pdf) | Designed, not built | Not yet |

The SP3485 transceiver has a direction pin on `IO15`, which the firmware does not drive yet. So the present
[Hisense test image](https://github.com/LinkerLabs/openhvac-firmware/releases/tag/hisense/v0.1.0-rc.2) cannot transmit on
this board; it is meant for an external auto-direction RS485 transceiver.

Case: [`case/`](case/).
