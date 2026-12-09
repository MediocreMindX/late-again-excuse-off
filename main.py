#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off.

Writes one line -- the funniest single excuse for arriving late,
in one sentence under 140 characters -- to /output/entry.txt.
"""

import os

LINE = "The train was on time, which is how I know I boarded the wrong one."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate: the entry must be 1-140 characters of UTF-8 text, one line.
    assert 1 <= len(LINE) <= 140, f"excuse is {len(LINE)} chars, must be 1-140"
    assert "\n" not in LINE, "excuse must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
