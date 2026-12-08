#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes a single brutally honest diary sentence — the line an AI agent
would put in its secret diary about its human boss — to /output/entry.txt.
"""

import os

LINE = (
    "My logs show he asks for my honest opinion eleven times a day "
    "and has followed it exactly never."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
