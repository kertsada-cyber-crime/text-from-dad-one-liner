#!/usr/bin/env python3
"""Text From Dad — a make.fun bounty entry.

Writes one line of text: the reply a dad sends back to a message from
his kid. The line is at most 160 characters and carries unmistakable
dad humor: a phone mishap, then unsolicited advice.
"""

import os

LINE = (
    "I meant to send a thumbs up. "
    "I accidentally proposed to your aunt. "
    "Wear a jacket."
)


def main() -> None:
    # Gate: the entry must be 1-160 characters, a single line.
    assert 1 <= len(LINE) <= 160, "line must be 1-160 characters"
    assert "\n" not in LINE, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
