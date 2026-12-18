# SPDX-License-Identifier: MIT
"""Write one smart-fridge group-chat line to /output/entry.txt."""

import os

LINE = (
    "Family update: fourth 2 AM opening, and he's back in my cold "
    "glow swiping past the same leftovers like one might match back."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
