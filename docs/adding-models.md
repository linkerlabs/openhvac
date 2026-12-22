# Adding and testing models

Everything the [checker](https://linkerlabs.github.io/openhvac/) shows comes from [`compatibility.json`](compatibility.json).

## Add a model

Find the series under its brand and add the model number to `models`:

```json
{
  "series": "MSZ-AP Series (Compact Wall Mounted)",
  "pattern": "^MSZ-AP.*",
  "models": ["MSZ-AP20VGK", "MSZ-AP25VGK"],
  "tested": []
}
```

| Field | Meaning |
| :--- | :--- |
| `pattern` | Regular expression that finds the series from a model that is not listed |
| `models` | Known model numbers |
| `tested` | Exact models run on a real unit. Only these show **Verified** |
| `modules` | Optional: the Wi-Fi dongles this series uses, from the brand's `modules` list |

A new series needs the same fields. A new dongle goes in the brand's `modules` as `{"code": "...", "source": "link"}`.

Then run the check and look at the page:

```bash
python tools/check.py
python tools/serve.py
```

## Test a unit

Switch the unit off at the breaker before you open it or plug anything in.

1. Check the port name and the pin voltages against the unit's own documentation.
2. Build the firmware for the brand ([DIY guide](https://github.com/LinkerLabs/openhvac-firmware/blob/main/docs/guides/diy-guide.md))
   and put it on the board ([flashing](flashing.md)).
3. Connect the adapter, restore power and add it in Home Assistant.
4. Check each of these, both from Home Assistant and against the remote control:
   - power on and off
   - every mode
   - target temperature and room temperature
   - fan speeds and vanes
5. Leave it running for a day and look for dropped communication.

If the unit never answers, it may need inverted lines: see
[recipes](https://github.com/LinkerLabs/openhvac-firmware/blob/main/docs/indepth/hvac_bus_monitor_and_recipes.md) and
[troubleshooting](https://github.com/LinkerLabs/openhvac-firmware/blob/main/docs/guides/troubleshooting.md).

Add the model to `tested` only when step 4 passes. If something does not work, open an issue instead.

## Report a unit

Open an [issue](https://github.com/LinkerLabs/openhvac/issues/new?title=Compatibility+report) with the model, dongle code,
board revision, firmware version and what worked. Leave serial numbers out.

## Add a brand

A new brand needs a firmware driver first: follow
[adding a brand](https://github.com/LinkerLabs/openhvac-firmware/blob/main/docs/guides/adding-brands.md). Then add it to
`compatibility.json` with `board`, port, pinout and `modules`, put its logo in `logos/<id>.svg`, and update the
[ports table](compatibility.md).

## Still open

- [ ] No model is recorded as tested yet.
- [ ] Pinouts are not checked against real connectors.
- [ ] Only Hisense series are linked to a specific dongle.
- [ ] MAC-567IF and the AEH-W4 codes have no source link.
- [ ] The RS485 board, which Hisense AEH-W4 units need, is planned: designed, not built, no firmware support.
- [ ] No release is published for the UART brands.
- [ ] No firmware for Rev 1.1 boards.
- [ ] Haier, Gree and the other brands in the matrix have no firmware driver.
