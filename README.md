# 2024-Cansat-Mission-Control

![WAVES, CanSat Mission Control](docs/images/cover.png)

**WAVES** is a desktop ground station for CanSat missions. Plug in your radio receiver, press connect, and it plots
live telemetry, tracks the flight state, sends commands and records everything. The whole screen is defined by a JSON
file, so it adapts to any device that talks over serial.

Built with Python, PySide6 and pyqtgraph. Status: alpha, developed on Windows.

![A simulated flight from liftoff to touchdown](docs/images/flight.gif)

*Simulated flight, sped up. Run it yourself with [`demo.py`](demo.py).*

## Features

- **Live dashboards**: line graphs with one to three curves, ground track, labels, flight state and mission clock.
- **Commands**: configurable buttons and a serial terminal to talk back to the CanSat.
- **Notifications**: messages from the CanSat pop up on screen and stay in a recent list.
- **Recording**: save telemetry to CSV. A raw log of the last session is always kept.
- **Google Drive backup**: optional upload of recordings when you stop them.
- **Themes and small mode**: dark, blue and light (still rough), plus a compact view with only the key values.

![Sending commands, reading notifications and opening the settings](docs/images/interface.gif)

| Blue theme | Small mode |
| :---: | :---: |
| <img src="docs/images/theme-blue.png" alt="Blue theme" height="380"> | <img src="docs/images/small-mode.png" alt="Small mode" height="380"> |

## Getting started

You need [uv](https://docs.astral.sh/uv/getting-started/installation/). It installs Python 3.13 and the dependencies on
the first run.

```shell
git clone https://github.com/martintxortiz/2024-Cansat-Mission-Control.git
cd 2024-Cansat-Mission-Control
uv run launcher.py
```

No hardware at hand? This runs the same app on a simulated flight. Press **CONNECT** to launch.

```shell
uv run demo.py
```

`requirements.txt` holds the original 2023 pins for Python 3.11 and is kept for reference.

## Packet format

Send one line of text per packet, ending in a newline. The first characters tell WAVES what it is:

```text
#TECNO_TLM:1;4.1;239.64;53.0;-0.44
#TECNO_MSG:INFO: Liftoff
```

- **Telemetry** is a list of numbers. Dashboards refer to each value by its position, starting at 0.
- **Messages** become notifications. The text must contain `INFO`, `WARNING`, `ERROR` or `DEBUG`, which sets the color.

The headers, the separator and the positions of the state and time values can be changed in the settings.

![Settings page](docs/images/settings.png)

## Dashboards

Two dashboards are included: `default`, a template, and `cansat`, the one shown above. To make your own:

```shell
uv run wm.py dashboard clone cansat my-mission
uv run wm.py dashboard edit my-mission
```

Then select it in the settings. Every widget and option is described in the [dashboard reference](docs/dashboards.md).

## Recordings

Press **RECORDING** to start and stop. Files are saved as `recordings/<mission>/<date>-<n>.csv`, with the date and time
added to the end of each row. `recordings/lastConnection.txt` holds the raw data of the last session and is cleared on
every start.

To back up to Google Drive, create an OAuth client for a desktop app in Google Cloud, import its credentials file, and
log in from the settings:

```shell
uv run wm.py cloud import path/to/credentials.json
```

## Manager

`wm.py` handles the maintenance tasks. Add `-h` to any command for help.

| Command | What it does |
| --- | --- |
| `uv run wm.py dashboard` | List, create, edit, clone, delete, import and export dashboards |
| `uv run wm.py cloud import <file>` | Import Google credentials |
| `uv run wm.py updateui` | Rebuild the Python code from the Qt Designer files |
| `uv run wm.py format <add\|remove> <dir>` | Add or remove the file headers and delete `__pycache__` |

## Not finished yet

Mission mode, shared rooms and settings sync have a place in the interface but do not work yet.

## License

[MIT](LICENSE.md). Copyright Martin Ortiz and Tecnoclub Elburgo.
