#!/usr/bin/env python3

from __future__ import annotations

import argparse
from pathlib import Path


TARGET = Path("config/boards/shields/caldera/Kconfig.defconfig")


def update_keyboard_name(path: Path, keyboard_name: str) -> None:
    keyboard_name = keyboard_name.replace("\\", "\\\\").replace('"', '\\"')
    lines = path.read_text(encoding="utf-8").splitlines()
    in_keyboard_name_block = False
    updated = False

    for index, line in enumerate(lines):
        stripped = line.strip()

        if stripped == "config ZMK_KEYBOARD_NAME":
            in_keyboard_name_block = True
            continue

        if in_keyboard_name_block and stripped.startswith("default "):
            lines[index] = f'    default "{keyboard_name}"'
            updated = True
            break

        if in_keyboard_name_block and stripped.startswith("config "):
            break

    if not updated:
        raise SystemExit(f"did not find CONFIG_ZMK_KEYBOARD_NAME in {path}")

    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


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
