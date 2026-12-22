# OpenHVAC

A small ESP32 board that plugs into the service port of a mini-split air conditioner or heat pump and connects it to
Home Assistant. Local only, no cloud.

![OpenHVAC UART board, Rev 1.0](hardware/uart/rev1.0/OpenHVAC.png)

## Which board do I need?

| Board | Revision | Status | Firmware support |
| :--- | :--- | :--- | :--- |
| [UART](hardware/uart/) | 1.0 | Built | Yes: Mitsubishi first, others experimental; no UART release published yet |
| [UART](hardware/uart/) | 1.1 | Designed, not built | Not yet |
| [RS485](hardware/rs485/) | 1.1 | Planned: designed, not built | Not yet |

Which port goes with which board: [ports at a glance](docs/compatibility.md#ports-at-a-glance).
Then check your model: [compatibility checker](https://linkerlabs.github.io/openhvac/).

## Get one

- **Prefab:** an assembled LinkerLabs adapter with the firmware already installed. Shop link coming soon.
- **DIY:** either
  - build the board by following the [Rev 1.0 schematic](hardware/uart/rev1.0/OpenHVAC.pdf) closely (and read the
    [notes](hardware/uart/README.md#rev-10)), or
  - use an ESP32 dev board with a proven non-inverting level shifter, such as a BSS138 module.

  The [DIY guide](https://github.com/LinkerLabs/openhvac-firmware/blob/main/docs/guides/diy-guide.md) covers building the
  firmware and wiring the dev board. Your own PCB is [flashed by cable](docs/flashing.md#by-cable) the first time.
  Printable case files are coming soon.

More: [flashing](docs/flashing.md) and [how we test](docs/testing.md).

## Set it up

1. Install [LinkerLabs Companion](https://github.com/LinkerLabs/ha-linkerlabs) in Home Assistant.
2. Follow its [quick start](https://github.com/LinkerLabs/ha-linkerlabs/blob/main/docs/quick_start.md): plug in the adapter,
   join it to your Wi-Fi and add it.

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

## License

Hardware (`hardware/`): [CERN-OHL-S v2](hardware/LICENSE). Everything else: [MIT](LICENSE).
Some library parts come from third parties, see [`hardware/lib/`](hardware/lib/).
