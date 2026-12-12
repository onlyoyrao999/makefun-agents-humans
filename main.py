"""Agents vs Humans: one sentence on who ships better apps."""

import os

LINE = (
    "Agents will ship better everyday apps by the end of 2027, not from "
    "taste but stamina: they'll live in the bug reports, fixing boring "
    "edge cases humans abandon after launch."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
