# OpenHVAC

A small ESP32 board that plugs into the service port of a mini-split air conditioner or heat pump and connects it to
Home Assistant. Local only, no cloud.

![OpenHVAC UART board, Rev 1.1](hardware/uart/rev1.1/OpenHVAC_UART.png)

## Which board do I need?

| Board | For units that talk | Revisions | Firmware support |
| :--- | :--- | :--- | :--- |
| [UART](hardware/uart/) | TTL serial (CN105, S21, CN-CNT, SmartPort) | 1.0 | Available, pre-release |
| [UART](hardware/uart/) | TTL serial | 1.1 | Not yet |
| [RS485](hardware/rs485/) | RS-485 | 1.1 | Not yet |

Check your unit first: [compatibility checker](https://linkerlabs.github.io/openhvac/) or the [full matrix](docs/compatibility.md).

## Get one

- **Buy an assembled adapter:** shop link coming soon.
- **Build it yourself:** the KiCad projects are in [`hardware/`](hardware/). Printable case files are coming soon.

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
