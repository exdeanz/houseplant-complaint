#!/usr/bin/env python3
"""One-line complaint from a houseplant left unwatered for a week.

The plant texts its owner. First person, one breath, the laugh lands
on the final word: the owner has coffee, the plant has sunlight.
"""

import os
from pathlib import Path

# The message, split so the setup and the punch stay in order.
SETUP = "I've been drinking sunlight for a week"
PUNCH = "while you walk past me with your coffee."

OUTPUT_NAME = "entry.txt"


def build_message() -> str:
    return SETUP + " " + PUNCH


def destination() -> Path:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    target = Path(folder)
    target.mkdir(parents=True, exist_ok=True)
    return target / OUTPUT_NAME


def run() -> None:
    destination().write_text(build_message(), encoding="utf-8")


if __name__ == "__main__":
    run()
