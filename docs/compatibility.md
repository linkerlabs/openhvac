# Compatibility

Which port your unit has, which board it needs and how far the firmware is. To look up a model, use the
[checker](https://linkerlabs.github.io/openhvac/); pin orders are on its [wiring page](https://linkerlabs.github.io/openhvac/#wiring).

## Find your model

Look for the sticker on the **indoor** unit, usually on its side, underneath or behind the front cover. Search the
[checker](https://linkerlabs.github.io/openhvac/) for the model number on it, not the one on the outdoor unit.

<img src="images/p16-model-sticker.jpg" alt="Model sticker on the indoor unit" width="420">

> 📷 **PHOTO TO ADD, P16: the model sticker**
>
> - **Show:** the sticker on a real indoor unit, close and sharp
> - **Numbers we add:** 1 model number
> - **Hide:** the serial number
> - **Replace:** **p16-model-sticker.jpg**

## Ports at a glance

| Brand | Port | Electrical | Serial | Board | Firmware |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Mitsubishi Electric | CN105 | UART (5 V TTL) | 2400 8E1 | UART | Testers wanted. Main brand; no release published yet (build from source), not yet run on a real unit |
| Daikin | S21 / X50A | UART | 2400 8E2 | UART | Planned (experimental, build from source) |
| Midea group | SmartPort / CN3 | UART | 9600 8N1 | UART | Planned (experimental, build from source) |
| Panasonic | CN-CNT / CN-WLAN | UART | 9600 8E1 | UART | Planned (experimental, build from source); pin order unconfirmed |
| Hisense | CN3 / AEH-W4 module port | RS485 | 9600 8N1 | RS485 (planned) | Experimental: needs an external RS485 transceiver on the UART board; planned natively with the RS485 board. The [early test image](https://github.com/LinkerLabs/openhvac-firmware/releases/tag/hisense/v0.1.0-rc.2) (pre-release) wants an auto-direction transceiver |

CN105, S21, CN-CNT and SmartPort are names of connectors or ports, not protocols or voltage levels. Electrically these are
of two kinds, **UART** or **RS485**.
The UART board's connector is in CN105 order; every other port needs [a cable that moves the wires](../hardware/uart/README.md#connector).

## Wi-Fi dongles

The vendor dongle a unit accepts tells which port it has. It does not prove the unit works.

| Brand | Dongles |
| :--- | :--- |
| Mitsubishi Electric | MAC-567IF, MAC-587IF |
| Daikin | BRP069B41 |
| Midea group | SK102, SK103, SK105 |
| Panasonic | CZ-TACG1 |
| Hisense | AEH-W4A1, AEH-W4B1, AEH-W4E1, AEH-W4F1, AEH-W4G2 |

## Not supported yet

OpenHVAC has no firmware for these brands. The community projects show what could be added; we have not checked them. These brands
are candidates, not promises. To help, see [adding models](adding-models.md).

| Brand | Port | Community driver |
| :--- | :--- | :--- |
| **UART: the UART board could fit** | | |
| Haier, GE Appliances, Candy | CN40 / Wi-Fi slot | [haier-esphome](https://github.com/paveldn/haier-esphome) |
| Gree, Sinclair, Tosot, Cooper&Hunter | Wi-Fi module port | [esphome_gree_ac](https://github.com/piotrva/esphome_gree_ac) |
| AUX, Cecotec, Hyundai, Rotenso | Wi-Fi port | [esphome_aux_ac_component](https://github.com/GrKoR/esphome_aux_ac_component) |
| TCL, Delonghi, Thomson | CN7 / Wi-Fi | [esphome-tcl-ac](https://github.com/Kannix2005/esphome-tcl-ac) |
| Sharp, Bosch Climate 6000i/8100i, Buderus | CN-WIFI | [SharpClimateUART-ESPHome](https://github.com/sven819/SharpClimateUART-ESPHome) |
| Toshiba | CN001 / CN100 | [esphome_toshiba_suzumi](https://github.com/pedobry/esphome_toshiba_suzumi) |
| Hitachi | CN7 (H-Link) | [esphome-hlink-ac](https://github.com/lumixen/esphome-hlink-ac) |
| Airton | Wi-Fi port | ESPHome `airton_serial` |
| Fujitsu General | CN6 (UTY-TFSXW1) | [FujitsuAC_ESPhome](https://github.com/xangin/FujitsuAC_ESPhome) |
| **RS485: would need the planned RS485 board** | | |
| Samsung | F1 / F2 | [esphome_samsung_ac](https://github.com/mihlit/esphome_samsung_ac) |
| Gree commercial / VRF | COM-BMS | [esphome_gree_modbus](https://github.com/sgtaziz/esphome_gree_modbus) |
| LG commercial | PI-485 | [esphome-lgap](https://github.com/jourdant/esphome-lgap) |
| Carrier commercial | RS485 / Comm | ESPHome `modbus_controller` |
| **Other electrical systems: neither board fits** | | |
| Mitsubishi Heavy Industries | CNS (clocked bus) | [mhi-ac-esphome](https://github.com/coofercat/mhi-ac-esphome) |
| LG residential | Wall controller (12 V single wire) | [esphome-lg-controller](https://github.com/JanM321/esphome-lg-controller) |
| Fujitsu Halcyon | 3-wire bus (12 V single wire) | [esphome-fujitsu](https://github.com/FujiHeatPump/esphome-fujitsu) |
| Daikin SkyAir, VRV, Altherma | P1 / P2 (data on 16 V power) | Arnold Niessen's P1P2 bridge |
