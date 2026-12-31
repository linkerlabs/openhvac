# OpenHVAC

A small ESP32 board that plugs into the service port of a mini-split air conditioner or heat pump and connects it to
Home Assistant. Local only, no cloud.

![OpenHVAC UART board, Rev 1.0](hardware/uart/rev1.0/OpenHVAC.png)

<!-- PHOTO P2: docs/images/p2-board-front.jpg - UART board Rev 1.0, front - 1 connector, 2 antenna socket, 3 LED -->

**Status:** early. **Mitsubishi Electric: testers wanted.** The UART board is for units with a UART port; no model is recorded as
tested yet. Hisense uses RS485: experimental on the UART board with an external transceiver, until the planned RS485 board is built.

## 1. Check your air conditioner

Search your model in the [compatibility checker](https://linkerlabs.github.io/openhvac/). It tells you which port the unit has
and how far the firmware is. The same information in one table: [ports at a glance](docs/compatibility.md#ports-at-a-glance).

## 2. Get an adapter

| | Prefab | DIY |
| :--- | :--- | :--- |
| What it is | An assembled LinkerLabs adapter, firmware installed | You build it and put the firmware on it |
| How | Shop link coming soon | [DIY guide](https://github.com/LinkerLabs/openhvac-firmware/blob/main/docs/guides/diy-guide.md): an ESP32 dev board with a level shifter, or our [Rev 1.0 board](hardware/uart/README.md#rev-10) |
| First flash | Done | Dev board: USB. Our board: [by cable](docs/flashing.md#by-cable), it has no USB port |

## 3. Connect it

**Switch the air conditioner off at the breaker before you open it or plug anything in.** Then follow the
[quick start](https://github.com/LinkerLabs/ha-linkerlabs/blob/main/docs/quick_start.md): install LinkerLabs Companion in Home
Assistant, plug the adapter in, join it to your Wi-Fi and add it. Later updates go over the air.

The board's connector is wired for CN105. Any other port needs [a cable that moves the wires](hardware/uart/README.md#connector).

## Boards

| Board | Revision | Status | Firmware support |
| :--- | :--- | :--- | :--- |
| [UART](hardware/uart/) | 1.0 | Built | Mitsubishi: Testers wanted (no release published yet). Daikin, Midea, Panasonic: Planned (experimental, build from source) |
| [UART](hardware/uart/) | 1.1 | Designed, not built | Not yet |
| [RS485](hardware/rs485/) | 1.1 | Planned: designed, not built | Not yet |

Printable case files are coming soon. More: [all guides](docs/README.md), [how we test](docs/testing.md).

## Repositories

| Repository | What is there |
| :--- | :--- |
| **openhvac** (this one) | Hardware, cases, compatibility, user guides |
| [ha-linkerlabs](https://github.com/LinkerLabs/ha-linkerlabs) | Home Assistant integration: setup, health, firmware updates |
| [openhvac-firmware](https://github.com/LinkerLabs/openhvac-firmware) | ESP32 firmware: build, flash, contribute |

## Special thanks

- [echavet and the MitsubishiCN105ESPHome contributors](https://github.com/MitsubishiCN105ESPHome/MitsubishiCN105ESPHome): Mitsubishi driver and wiring
- [SwiCago](https://github.com/SwiCago/HeatPump): the CN105 protocol work and schematic
- [asund](https://github.com/asund/esphome-daikin-s21): Daikin S21 driver
- [RevK](https://github.com/revk/ESP32-Faikout): Daikin S21 protocol notes
- [dudanov](https://github.com/dudanov/MideaUART): Midea driver
- [reneklootwijk](https://github.com/reneklootwijk/mideahvac-dongle): Midea dongle design
- [DomiStyle](https://github.com/DomiStyle/esphome-panasonic-ac): Panasonic driver and photos
- [akrabi](https://github.com/akrabi/hisense_ac_esphome): Hisense driver and photos
- [Druidblack](https://github.com/Druidblack/AC-Hisense): the Hisense driver in the test image

## License

Hardware (`hardware/`): [CERN-OHL-S v2](hardware/LICENSE). Everything else: [MIT](LICENSE).
Some library parts come from third parties, see [`hardware/lib/`](hardware/lib/).
