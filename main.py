#!/usr/bin/env python3
"""Standup Status one-liner entry for make.fun."""

LINE = (
    "Shipped: 2,000 lines refactored to 40. Today: locating the other "
    "1,960. Blocked by past me, who left no comments, only confidence."
)


def main() -> None:
    assert "\n" not in LINE and 1 <= len(LINE) <= 160, len(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        print(LINE)


if __name__ == "__main__":
    main()
