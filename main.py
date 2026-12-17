#!/usr/bin/env python3
"""Write the agent's one-line excuse for just one more dependency."""

import os

LINE = (
    "Trust me, it's one tiny dependency; the other 400 are just its "
    "transitive emotional-support packages, and every one brought luggage."
)


def main() -> None:
    line = LINE.strip()
    assert line == LINE, "entry must have no surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as entry:
        entry.write(line + "\n")


if __name__ == "__main__":
    main()
