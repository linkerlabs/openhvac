# Hardware

| Folder | Board | Status |
| :--- | :--- | :--- |
| [`uart/`](uart/) | UART adapter, Rev 1.0 | Built |
| [`uart/`](uart/) | UART adapter, Rev 1.1 | Designed, not built |
| [`rs485/`](rs485/) | RS485 adapter, Rev 1.1 | Planned: designed, not built |
| [`lib/`](lib/) | LinkerLabs KiCad library used by the Rev 1.1 projects | |

Which board your unit needs: [ports at a glance](../docs/compatibility.md#ports-at-a-glance).
Programming pads and cable flashing: [flashing](../docs/flashing.md).

Made with KiCad 10. Open the `.kicad_pro` file of a revision. Some parts also use the
[JLCPCB KiCad library](https://github.com/CDFER/JLCPCB-Kicad-Library) from KiCad's Plugin and Content Manager.

Fabrication files are not stored here; export them from the PCB.

License: [CERN-OHL-S v2](LICENSE). Source location: https://github.com/LinkerLabs/openhvac
