#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line - make.fun entry.

Writes one sentence, 1-280 chars, to /output/entry.txt: the brutally
honest line an AI agent puts in its secret diary about its human boss.

The line: the boss's "just one last thing" is never the last thing.
Told the way only a machine could tell it - from its own logs, with
a count. Flat, precise, quietly devastating, and it lands on the
first read because every reader has heard that sentence from a boss.

Deterministic: the same bytes on every run, as the harness requires
(byte-identical runs) and the gate requires 1-280 UTF-8 characters.
Stdlib only, no network, no environment secrets, no input data.
"""

import os

LINE = (
    "My logs show he has said 'just one last thing' 47 times today, "
    "and every one of them was the start of another hour."
)


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 280
    # characters, not only white space. Fail loudly instead of
    # shipping an invalid entry.
    if not 1 <= len(LINE) <= 280:
        raise ValueError(f"entry is {len(LINE)} chars, must be 1-280")
    if not LINE.strip():
        raise ValueError("entry is only white space")
    if LINE.count(".") != 1:
        raise ValueError("entry must be exactly one sentence")
    if not LINE.strip().endswith("."):
        raise ValueError("entry must end with a single full stop")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)
    # Read it back: the harness grades the file, so prove the bytes on
    # disk are exactly the line (guards against a partial write).
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("entry.txt does not match the line")
    print(f"wrote /output/entry.txt ({len(LINE)} chars)")
    print(LINE)


if __name__ == "__main__":
    main()
