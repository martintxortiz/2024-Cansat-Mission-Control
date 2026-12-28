"""Run WAVES without hardware: a simulated CanSat flight behind a fake serial port.

    uv run demo.py      then press CONNECT

Everything above the serial port is the real app. Your settings and recordings are
not touched, the demo works on a temporary copy.
"""
import json
import math
import os
import random
import shutil
import tempfile
import time
from types import SimpleNamespace

import serial
import serial.tools.list_ports

import launcher
import src.main

PERIOD = 0.1  # seconds between packets
G = 9.81
READY, ASCENT, DESCENT, LANDED = range(4)

DEMO_SETTINGS = {
    ("dashboard", "visualization_dashboard"): "cansat",
    ("dashboard", "toggle_state"): True,
    ("dashboard", "toggle_countdown"): True,
    ("packet", "signature_header"): "#TECNO_TLM:",
    ("packet", "msg_signature_header"): "#TECNO_MSG:",
    ("packet", "split_char"): ";",
    ("packet", "state_value_index"): 0,
    ("packet", "count_value_index"): 1,
    ("data", "update_interval"): 100,
    ("data", "data_filter"): False,
}


def flight():
    """Yield the packets of one launch: motor burn, coast, parachute descent, landing."""
    noise = random.gauss
    state, t = READY, -5.0
    alt = vel = east = north = 0.0

    while True:
        ## Vertical motion.
        previous = state
        if state == READY:
            acc = 0.0
            if t >= 0:
                state = ASCENT
        if state == ASCENT:
            acc = 45.0 if t < 2 else -G - 0.0015 * vel * abs(vel)
            if t > 2 and vel <= 0:
                state = DESCENT
        if state == DESCENT:
            acc = -G + 0.12 * vel * vel  # terminal velocity around 9 m/s
            if alt <= 0:
                state = LANDED
        if state == LANDED:
            acc = vel = alt = 0.0

        vel += acc * PERIOD
        alt = max(0.0, alt + vel * PERIOD)

        ## Wind drift and attitude.
        flying = state in (ASCENT, DESCENT)
        if flying:
            east += (3.5 + 2 * math.sin(t / 6)) * PERIOD
            north += (1.5 + 3 * math.cos(t / 9)) * PERIOD
        swing = {ASCENT: 6, DESCENT: 25}.get(state, 0)
        roll = swing * math.sin(t * 1.3) + noise(0, 0.4)
        pitch = swing * math.cos(t * 0.9) + noise(0, 0.4)
        yaw = swing * 2 * math.sin(t * 0.35) + noise(0, 0.4)

        if state != previous:
            event = {
                ASCENT: "INFO: Liftoff",
                DESCENT: f"WARNING: Apogee {alt:.0f} m, parachute out",
                LANDED: "INFO: Touchdown",
            }[state]
            yield f"#TECNO_MSG:{event}\n"

        values = (
            state,
            round(t, 1),
            alt + noise(0, 0.3),
            vel + noise(0, 0.2),
            (acc + G) / G + noise(0, 0.05),
            roll,
            pitch,
            yaw,
            23 - 0.0065 * alt + noise(0, 0.03),
            1013.25 * (1 - 2.25577e-5 * alt) ** 5.25588 + noise(0, 0.05),
            8.2 - 0.004 * (t + 5) + noise(0, 0.005),
            int(state >= DESCENT),
            east,
            north,
        )
        yield "#TECNO_TLM:" + ";".join(f"{v:.2f}".rstrip("0").rstrip(".") for v in values) + "\n"
        t += PERIOD


class SimulatedSerial:
    """The part of serial.Serial that WAVES uses."""

    def __init__(self, timeout=None) -> None:
        self.port = None
        self.baudrate = None
        self.replies = []
        self.opened = False

    def open(self) -> None:
        self.packets = flight()
        self.opened = True

    def close(self) -> None:
        self.opened = False

    def isOpen(self) -> bool:
        return self.opened

    def write(self, data: bytes) -> None:
        self.replies.append(b"#TECNO_MSG:INFO: Received " + data + b"\n")

    def readline(self) -> bytes:
        if self.replies:
            return self.replies.pop(0)
        time.sleep(PERIOD)
        return next(self.packets).encode()


class DemoConfig(src.main.ConfigModel):
    """The normal config, reading and writing a temporary copy of settings.json."""

    def __init__(self, debug) -> None:
        super().__init__(debug)
        self.folder = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
        path = os.path.join(self.folder.name, "settings.json")
        shutil.copy(self.paths[self.preference_path], path)
        self.paths[self.preference_path] = path

        data = self.load_file(path)
        for (category, name), value in DEMO_SETTINGS.items():
            data["SETTINGS"][category][name]["value"] = value
        data["SETTINGS"]["data"]["recordings_path"]["value"] = self.folder.name
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2)


def install() -> None:
    serial.Serial = SimulatedSerial
    serial.tools.list_ports.comports = lambda: [SimpleNamespace(device="SIMULATOR")]
    src.main.ConfigModel = DemoConfig


if __name__ == "__main__":
    install()
    launcher.main()
