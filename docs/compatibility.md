# OpenHVAC Compatibility Matrix & Protocol Specification

This document provides a comprehensive market and technical analysis of all HVAC manufacturers and protocols compatible with or targetable by the **OpenHVAC** platform. 

It maps each brand ecosystem to its physical connectors, electrical layer, baud rate framing, existing open-source libraries, and current hardware compatibility against **the OpenHVAC boards**.

---

## 1. Boards

The [UART board](../hardware/uart/) covers Tier 1. Tier 2 needs the [RS485 board](../hardware/rs485/), which the firmware does not support yet.
Machine-readable data: [`compatibility.json`](compatibility.json).

### Compatibility Tiers Defined

| Tier | Interface Architecture | Board | Description |
| :--- | :--- | :--- | :--- |
| **Tier 1** | **Direct TTL UART (5V / 3.3V)** | **UART** | Direct connection to OpenHVAC level-shifted HVAC UART (`GPIO16/17`). |
| **Tier 2** | **RS-485 Differential Bus** | **RS485** | Differential bus, through the transceiver on the RS485 board. |
| **Tier 3** | **LIN / 1-Wire / SPI / Carrier**| **None** | Requires specialized analog demodulation, LIN transceivers, or SPI. |

---

## Wi-Fi dongles

The vendor dongle a unit accepts tells which port it has. It does not prove the unit works.

| Brand | Dongles | Board |
| :--- | :--- | :--- |
| Mitsubishi Electric | MAC-567IF, MAC-587IF | UART |
| Daikin | BRP069B41 | UART |
| Midea Group | SK102, SK103, SK105 | UART |
| Panasonic | CZ-TACG1 | UART |
| Hisense | AEH-W4A1, AEH-W4B1, AEH-W4E1, AEH-W4F1, AEH-W4G2 | RS485 |

Pin names marked `OHVAC_RX` and `OHVAC_TX` are the adapter's own lines: connect the unit pin to that signal.

## 2. Tier 1: Direct Drop-in (UART board)

All systems in this tier communicate over standard asynchronous full-duplex serial (TTL 5V or 3.3V) and connect directly to the UART board without extra external silicon.

| Brand / Ecosystem | OEM Protocol | Connector Type & Port Name | Default Pinout | UART Config | Community / ESPHome Driver | OpenHVAC status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Mitsubishi Electric** | CN105 Protocol | **JST PAP-05V-S** (5-pin 2.0mm pitch)<br>Port: `CN105` | 1: 12V/5V<br>2: GND<br>3: 5V<br>4: OHVAC_RX (GPIO16)<br>5: OHVAC_TX (GPIO17) | 2400 baud<br>8 data bits<br>Parity: EVEN<br>1 stop bit | [`echavet/MitsubishiCN105ESPHome`](https://github.com/echavet/MitsubishiCN105ESPHome) | **Supported**<br>([profile](https://github.com/LinkerLabs/openhvac-firmware/blob/main/yaml/brands/mitsubishi.yaml)) |
| **Daikin** | S21 Serial | **JST EHR-5** (5-pin 2.5mm) or **JST PAP-05V-S** (2.0mm)<br>Port: `S21` or `X50A` | 1: GND<br>2: 5V<br>3: OHVAC_TX (GPIO17)<br>4: OHVAC_RX (GPIO16)<br>5: 12V / NC | 2400 baud<br>8 data bits<br>Parity: EVEN<br>2 stop bits | [`asund/esphome-daikin-s21`](https://github.com/asund/esphome-daikin-s21) or Faikin engine | **Experimental**<br>([profile](https://github.com/LinkerLabs/openhvac-firmware/blob/main/yaml/experimental/daikin.yaml)) |
| **Midea Ecosystem**<br>*(Midea, Carrier, MrCool, Pioneer, Senville, Bosch 3000i/5000i, Comfee, Kaysun, Lennox)* | Midea SmartPort / UART | **USB Type-A** (Female socket on display board) or **JST-XH 4-pin** (2.5mm)<br>Port: `SmartPort` / `CN3` | 1: 5V (VCC)<br>2: OHVAC_RX (GPIO16)<br>3: OHVAC_TX (GPIO17)<br>4: GND | 9600 baud<br>8 data bits<br>Parity: NONE<br>1 stop bit | Core ESPHome `platform: midea`<br>[`dudanov/MideaUART`](https://github.com/dudanov/MideaUART) | **Experimental**<br>([profile](https://github.com/LinkerLabs/openhvac-firmware/blob/main/yaml/experimental/midea.yaml)) |
| **Panasonic** | CN-CNT Serial | **JST PAP-05V-S** (5-pin 2.0mm pitch)<br>Port: `CN-CNT` / `CN-WLAN` | 1: 12V/5V<br>2: GND<br>3: OHVAC_RX (GPIO16)<br>4: OHVAC_TX (GPIO17)<br>5: Reset / 5V | 9600 baud<br>8 data bits<br>Parity: EVEN<br>1 stop bit | [`DomiStyle/esphome-panasonic-ac`](https://github.com/DomiStyle/esphome-panasonic-ac) | **Experimental**<br>([profile](https://github.com/LinkerLabs/openhvac-firmware/blob/main/yaml/experimental/panasonic.yaml)) |
| **Haier Ecosystem**<br>*(Haier, GE Appliances, Casarte, Candy)* | SmartAir2 / hOn Protocol | **USB Type-A** (Module port) or **JST-XH 4-pin** (2.5mm)<br>Port: `CN40` / Wi-Fi Slot | 1: 5V<br>2: TX (Green)<br>3: RX (White)<br>4: GND (Black) | 9600 baud<br>8 data bits<br>Parity: NONE<br>1 stop bit | Core ESPHome `platform: haier`<br>[`paveldn/haier-esphome`](https://github.com/paveldn/haier-esphome) | **Ready for Integration** (Native ESPHome) |
| **Gree Ecosystem**<br>*(Gree, Sinclair, Tosot, Cooper&Hunter, Daizuki, TGM, Viessmann Vitoclima)* | Gree Serial (Wi-Fi module port) | **JST-SM 4-pin** or **JST-ZH 4-pin** (1.5mm) / **PH 4-pin** (2.0mm)<br>Port: `CN1` / `CN2` / Wi-Fi | 1: 12V (or 5V)<br>2: GND<br>3: TX<br>4: RX | 4800 baud<br>8 data bits<br>Parity: EVEN<br>1 stop bit | [`piotrva/esphome_gree_ac`](https://github.com/piotrva/esphome_gree_ac)<br>[`gekkehenkie11/esphome_gree_ac`](https://github.com/gekkehenkie11/esphome_gree_ac) | **Ready for Integration** |
| **AUX Group**<br>*(AUX, Cecotec, Hyundai, Rotenso)* | AUX Serial | **JST-XH 4-pin** or **5-pin** (2.5mm)<br>Port: Wi-Fi Port | 1: 12V/5V<br>2: GND<br>3: TX<br>4: RX | 4800 baud<br>8 data bits<br>Parity: EVEN<br>1 stop bit | [`GrKoR/esphome_aux_ac_component`](https://github.com/GrKoR/esphome_aux_ac_component) | **Ready for Integration** |
| **TCL**<br>*(TCL, Delonghi, Thomson, retailer white-labels)* | TCL Serial | **JST-PH 4-pin** (2.0mm) or **JST-XH 4-pin** (2.5mm)<br>Port: `CN7` / Wi-Fi | 1: 5V<br>2: GND<br>3: TX<br>4: RX | 9600 baud<br>8 data bits<br>Parity: EVEN<br>1 stop bit | [`Kannix2005/esphome-tcl-ac`](https://github.com/Kannix2005/esphome-tcl-ac) | **Ready for Integration** |
| **Sharp / Bosch Group**<br>*(Sharp, Bosch Climate 6000i/8100i, Buderus Logacool, IVT Aero)* | Sharp UART | **JST-XH 4-pin** (2.5mm) or **JST-PH 4-pin** (2.0mm)<br>Port: `CN-WIFI` | 1: 5V<br>2: GND<br>3: TX<br>4: RX | 9600 baud<br>8 data bits<br>Parity: EVEN<br>1 stop bit | [`sven819/SharpClimateUART-ESPHome`](https://github.com/sven819/SharpClimateUART-ESPHome) | **Ready for Integration** |
| **Toshiba**<br>*(Suzumi, Daiseikai, Shorai)* | TCC-Link / Serial | **JST-PH 5-pin** (2.0mm) / 4-pin Header<br>Port: `CN001` / `CN100` | 1: 5V<br>2: GND<br>3: TX<br>4: RX | 9600 baud<br>8 data bits<br>Parity: EVEN<br>1 stop bit | [`pedobry/esphome_toshiba_suzumi`](https://github.com/pedobry/esphome_toshiba_suzumi) | **Ready for Integration** |
| **Hitachi** | H-Link CN7 Serial | **JST PAP-05V-S** (5-pin 2.0mm) or **JST-XH 4-pin**<br>Port: `CN7` (SPX-WFG01/02 interface) | 1: 12V/5V<br>2: GND<br>3: TX<br>4: RX | 9600 baud<br>8 data bits<br>Parity: ODD<br>1 stop bit | [`lumixen/esphome-hlink-ac`](https://github.com/lumixen/esphome-hlink-ac) | **Ready for Integration** |
| **Airton** | Airton Serial 0x21 | **JST-XH 4-pin** (2.5mm)<br>Port: Wi-Fi Port | 1: 12V/5V<br>2: GND<br>3: TX<br>4: RX | 9600 baud<br>8 data bits<br>Parity: NONE<br>1 stop bit | Core ESPHome `platform: airton_serial` | **Ready for Integration** (Native ESPHome) |
| **Fujitsu General**<br>*(Fujitsu, General, Fuji Electric)* | FGLair Serial | **JST PAP-04V-S** (4-pin 2.0mm pitch)<br>Port: `CN6` (UTY-TFSXW1 interface) | 1: 12V/5V<br>2: GND<br>3: TX<br>4: RX | 9600 baud<br>8 data bits<br>Parity: NONE<br>1 stop bit | [`xangin/FujitsuAC_ESPhome`](https://github.com/xangin/FujitsuAC_ESPhome) | **Ready for Integration** |

---

## 3. Tier 2: RS-485 Differential Bus (RS485 board)

> [!WARNING]  
> These systems transmit differential data over a 2-wire balanced line ($A / B$). Do not connect them to the UART board: it will not work and could damage it. Use the RS485 board.

| Brand / Ecosystem | OEM Protocol | Connector Type & Port Name | Default Pinout | UART Config | Community / ESPHome Driver | OpenHVAC status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Hisense Ecosystem**<br>*(Hisense, Kelon, Gorenje, ASKO, York residential)* | AEH-W4 Module Protocol | **JST-XH 4-pin** (2.5mm) or **JST-PH 4-pin**<br>Port: `CN3` (AEH-W441 slot) | 1: 12V (or 5V)<br>2: GND<br>3: RS485-A<br>4: RS485-B | 9600 baud<br>8 data bits<br>Parity: NONE<br>1 stop bit | [`akrabi/hisense_ac_esphome`](https://github.com/akrabi/hisense_ac_esphome)<br>[`Druidblack/AC-Hisense`](https://github.com/Druidblack/AC-Hisense) | **Needs RS485 board**<br>*(AEH-W4 modules; firmware support pending)* |
| **Samsung**<br>*(WindFree, CAC, DVM S, EHS Heat Pumps)* | NASA Protocol & Non-NASA | **2-pin / 4-pin Screw Terminal** or JST Header<br>Port: `F1 / F2` (Outdoor/Indoor Bus) | 1: F1 (RS485-A)<br>2: F2 (RS485-B)<br>3: VCC (optional)<br>4: GND (optional) | 9600 baud<br>8 data bits<br>Parity: NONE<br>1 stop bit | [`mihlit/esphome_samsung_ac`](https://github.com/mihlit/esphome_samsung_ac)<br>[`Beormund/esphome-samsung-nasa`](https://github.com/Beormund/esphome-samsung-nasa)<br>[`paolostivanin/nasactl`](https://github.com/paolostivanin/nasactl) | **Needs RS485 board**<br>*(firmware support pending)* |
| **Gree Commercial / VRF** | Modbus RTU (COM-BMS) | **2-pin Screw Terminal** or 4-pin terminal block<br>Port: `COM-BMS` / `CN3` | 1: RS485-A<br>2: RS485-B<br>3: GND (Shield) | 9600 baud<br>8 data bits<br>Parity: NONE<br>1 stop bit | [`sgtaziz/esphome_gree_modbus`](https://github.com/sgtaziz/esphome_gree_modbus) | **Needs RS485 board**<br>*(firmware support pending)* |
| **LG Electronics (Commercial)** | LGAP / PI-485 Bus | **Screw Terminal Block** on Outdoor Unit / PI-485 board<br>Port: `SODU / CEN` | 1: BUS-A (RS485-A)<br>2: BUS-B (RS485-B) | 9600 baud<br>8 data bits<br>Parity: NONE<br>1 stop bit | [`jourdant/esphome-lgap`](https://github.com/jourdant/esphome-lgap) | **Needs RS485 board**<br>*(firmware support pending)* |
| **Carrier Commercial** | Modbus RTU / CCN | **Screw Terminal Block**<br>Port: `RS485 / Comm` | 1: Net+ (A)<br>2: Net- (B)<br>3: Ground | 9600 / 19200 baud | ESPHome core `modbus_controller` | **Needs RS485 board**<br>*(firmware support pending)* |

---

## 4. Tier 3: LIN, 1-Wire, Synchronous SPI & Proprietary (no board)

> [!CAUTION] Custom Front-End Required  
> These systems use non-standard electrical protocols (12V single-wire LIN, synchronous SPI clocking, or DC power line modulation) and cannot be interfaced using standard UART transceivers without custom front-end analog circuits.

| Brand / Ecosystem | OEM Protocol | Connector Type & Port Name | Physical Layer Specification | Community / ESPHome Driver | OpenHVAC status |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Mitsubishi Heavy Industries (MHI)**<br>*(SRK, SRC series)* | MHI Serial / CNS | **JST PAP-05V-S** (5-pin 2.0mm pitch)<br>Port: `CNS` | Synchronous SPI-like bus (SCK, MOSI, MISO, 5V, GND) | [`coofercat/mhi-ac-esphome`](https://github.com/coofercat/mhi-ac-esphome)<br>[`absalom-muc/MHI-AC-Ctrl`](https://github.com/absalom-muc/MHI-AC-Ctrl) | **Unsupported**<br>*(Requires SPI hardware pins & clock synchronization)* |
| **LG Electronics (Residential)** | LG Wired Controller Bus<br>*(PREMTB100, PREMTA200)* | **3-Wire Screw Terminal** or header<br>Port: Wall Controller Terminal | 12V Single-Wire Half-Duplex LIN-like serial (13-byte or 6-byte frames) | [`JanM321/esphome-lg-controller`](https://github.com/JanM321/esphome-lg-controller)<br>[`Flameeyes/esphome-lg-pqrcuds0`](https://github.com/Flameeyes/esphome-lg-pqrcuds0) | **Unsupported**<br>*(Requires 12V LIN transceiver like TJA1020/MCP2025)* |
| **Fujitsu Halcyon (Wired Bus)** | Halcyon 3-Wire Bus | **3-Wire Screw Terminal** (Terminals 1, 2, 3) | 12V Single-Wire serial communication bus | [`FujiHeatPump/esphome-fujitsu`](https://github.com/FujiHeatPump/esphome-fujitsu) | **Unsupported**<br>*(Requires LIN transceiver circuit)* |
| **Daikin P1/P2**<br>*(SkyAir, VRV, Daikin Altherma)* | Daikin Home Bus System (HBS) | **2-Wire Non-Polarized Screws**<br>Port: `P1 / P2` | 16V DC Power-Modulated Differential Bus (Data modulated on DC power) | Arnold Niessen P1P2 Bridge / discrete comparator frontend | **Unsupported**<br>*(Requires dedicated demodulator IC MM1192 or discrete analog comparator)* |
