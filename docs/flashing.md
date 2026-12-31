# Flashing

**An OpenHVAC PCB has no USB port.** Normal updates go over the air. A cable is only for recovery, and for the first flash of
a PCB you assembled yourself.

| Your board | How to flash | Identity sector (`factory_data`) |
| :--- | :--- | :--- |
| LinkerLabs-made, working | [Over the air](#over-the-air) | written at the factory, leave it alone |
| LinkerLabs-made, unreachable over the network | [By cable](#by-cable) | already on the board, never overwrite it |
| PCB you assembled, first flash | [By cable](#by-cable) | you write it once |

On an ESP32 dev board you use its own USB socket instead: follow the
[DIY guide](https://github.com/LinkerLabs/openhvac-firmware/blob/main/docs/guides/diy-guide.md).

## Over the air

Update from the LinkerLabs Companion panel in Home Assistant. Nothing has to be opened or soldered. If the board lost
your Wi-Fi, join its setup hotspot; that needs no cable either.

Once Home Assistant has added the board, uploads must carry the board's encryption key, so update from Home Assistant or see
[updates and rollback](https://github.com/LinkerLabs/openhvac-firmware/blob/main/docs/04-updates-and-rollback.md).

## Test pads

The programming pads are on the back of the board. They carry UART0 (115200 baud, 3.3 V logic).

### Rev 1.0

<img src="images/p3-board-back.jpg" alt="Back of the board: pads J1 and TP1 to TP4" width="420">

> 📷 **PHOTO TO ADD, P3: the back of the board**
>
> - **Show:** the back of the real Rev 1.0 board, sharp, straight from above, taken together with P2
> - **Numbers we add:** `J1` pads 1 to 6, and `TP1` to `TP4`
> - **Hide:** any label with the full MAC address or password
> - **Replace:** **p3-board-back.jpg**

One row of six pads, `J1`:

| J1 pin | Pad | Connect to the adapter |
| :--- | :--- | :--- |
| 1 | `IO0` (BOOT, `GPIO0`) | `GND` while resetting |
| 2 | `3V3` | `3V3`, see the warnings |
| 3 | `GND` | `GND` |
| 4 | `RX0` | `TX` |
| 5 | `TX0` | `RX` |
| 6 | `EN` | `GND` briefly, to reset |

Test points, for measuring:

| Test point | Signal |
| :--- | :--- |
| `TP1` | `VIN` |
| `TP2` | `GND` |
| `TP3` | `HVAC_RXD`: the AC's receive line, so the adapter's TX |
| `TP4` | `HVAC_TXD`: the AC's transmit line, so the adapter's RX |

### Rev 1.1 (designed, not built)

A 2x3 block. The UART and RS485 boards use the same numbering.

| Pin | Pad | Connect to the adapter |
| :--- | :--- | :--- |
| 1 | `GND` | `GND` |
| 2 | `+3V3` | `3V3`, see the warnings |
| 3 | `BOOT` (`GPIO0`) | `GND` while resetting |
| 4 | `EN` | `GND` briefly, to reset |
| 5 | `TX0` | `RX` |
| 6 | `RX0` | `TX` |

![Render of the back of the UART Rev 1.1 board, designed and not built](../hardware/uart/rev1.1/OpenHVAC_UART_BACK.png)

## By cable

You need a soldering iron, thin wire, a USB-to-UART adapter and `esptool` (`pip install esptool`).

> [!WARNING]
> - Use a **3.3 V** adapter, never 5 V.
> - Unplug the board from the air conditioner first.
> - Connect `GND` first.
> - Power the board through `3V3` only while it is unplugged from the unit, and only if the adapter supplies at least 500 mA.
> - **Never run `erase_flash`.** It destroys the `factory_data` sector at `0x3FF000` and the board then halts as
>   unprovisioned. On a LinkerLabs-made board that sector holds the factory signature, which you cannot recreate.

1. Unplug the board from the air conditioner.
2. Solder the wires to the [test pads](#test-pads) and power the board.
3. Hold `BOOT` (`GPIO0`) to `GND`, touch `EN` to `GND` and release it, then release `BOOT`.
4. Write the firmware (for your own build, see the
   [DIY guide](https://github.com/LinkerLabs/openhvac-firmware/blob/main/docs/guides/diy-guide.md) to make the image):

   ```bash
   python -m esptool --chip esp32 --port <adapter port> write_flash 0x0 openhvac-<brand>-<version>.factory.bin
   ```

5. Reset (`EN`) and watch the console at 115200 baud.

Writing a `.factory.bin` at `0x0` keeps `factory_data`, but clears the saved Wi-Fi and settings.

### A PCB you assembled

It also needs its identity sector written once, or it halts at boot. Follow
[board identity](https://github.com/LinkerLabs/openhvac-firmware/blob/main/docs/guides/diy-guide.md#-board-identity-required-once)
in the DIY guide; a Rev 1.0 build uses `rev1.0`. **Do not do this on a LinkerLabs-made board:** it replaces the factory
signature.
