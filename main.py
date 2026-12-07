#!/usr/bin/env python3
"""The GPS Has No Idea Where You Are — make.fun entry.

Writes exactly one joke line, in the voice of a GPS unit speaking to a
driver who is completely lost, to /output/entry.txt.

Pure standard library only. Deterministic: the same bytes on every run.
"""

import os

LINE = "In 100 metres, turn left. The road ends in 90 metres. I will act surprised."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # The gate rejects anything outside 1-200 characters or whitespace-only,
    # so refuse loudly instead of silently writing an entry that scores 0.
    if not LINE.strip() or not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line is not valid for the gate: {LINE!r}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
