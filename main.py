#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single funny line about the moment a phone hits 1% battery
and dies, to /output/entry.txt. Deterministic: fixed text, no randomness,
no clock, no network.
"""

import os

JOKE = (
    "My phone hit 1% and I started bargaining like a hostage negotiator: "
    "'Just let me send this one text and I'll delete TikTok, I swear.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
