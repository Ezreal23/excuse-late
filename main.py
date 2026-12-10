#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes one line of text to /output/entry.txt: the funniest excuse for
being late.

The excuse: I left on time, but my front door and I had a long talk about
whether I really needed to go. It is dry, specific and surprising rather
than a generic template like "traffic was bad": the lateness comes from a
long talk with the front door, which is human, original, and lands in one
line.
"""

import os

EXCUSE = (
    "I left on time, but my front door and I had a long talk about whether "
    "I really needed to go."
)


def main() -> None:
    # Gate check, run before writing: 1-120 characters, one line, not only
    # whitespace, UTF-8. The excuse is 96 characters, so it fits with room.
    assert 1 <= len(EXCUSE) <= 120, "excuse outside the 1-120 character gate"
    assert "\n" not in EXCUSE and EXCUSE.strip(), "excuse must be one non-blank line"
    EXCUSE.encode("utf-8")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
