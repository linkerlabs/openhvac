# Guides

In the order you need them:

1. [Which port, which board](compatibility.md#ports-at-a-glance), or search your model in the [checker](https://linkerlabs.github.io/openhvac/)
2. [Build it yourself](https://github.com/LinkerLabs/openhvac-firmware/blob/main/docs/guides/diy-guide.md) (skip this with a prefab adapter)
3. [Board connector and cable](../hardware/uart/README.md#connector)
4. [Add the adapter to Home Assistant](https://github.com/LinkerLabs/ha-linkerlabs/blob/main/docs/quick_start.md)

When you need them:

- [Flashing an OpenHVAC board](flashing.md): over the air, or by cable
- [Troubleshooting](https://github.com/LinkerLabs/openhvac-firmware/blob/main/docs/guides/troubleshooting.md)
- [How we test](testing.md)
- [Adding and testing models](adding-models.md)
- [Ports, dongles and brands not supported yet](compatibility.md). `index.html` and `compatibility.json` are the online checker.

## Preview the site

```bash
python tools/serve.py    # or double-click tools/serve.bat
```

The browser reloads when a file in `docs/` changes.
