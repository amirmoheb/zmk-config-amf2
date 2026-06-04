#!/usr/bin/env python3

from __future__ import annotations

import argparse
import re
from pathlib import Path


TARGET = Path("config/boards/shields/caldera/Kconfig.defconfig")


def update_keyboard_name(path: Path, keyboard_name: str) -> None:
    keyboard_name = keyboard_name.replace("\\", "\\\\").replace('"', '\\"')
    text = path.read_text(encoding="utf-8")
    updated = re.sub(
        r'^(    default )"[^"]*"$',
        rf'\1"{keyboard_name}"',
        text,
        flags=re.MULTILINE,
    )
    if updated == text:
        raise SystemExit(f"did not find CONFIG_ZMK_KEYBOARD_NAME in {path}")
    path.write_text(updated, encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Update the ZMK keyboard name default in the shield Kconfig."
    )
    parser.add_argument(
        "--name",
        required=True,
        help="Keyboard name to write into the ZMK config files.",
    )
    args = parser.parse_args()

    update_keyboard_name(TARGET, args.name)


if __name__ == "__main__":
    main()
