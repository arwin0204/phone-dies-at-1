#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest.

Writes a single funny line about the moment a phone hits 1% battery
and dies, to /output/entry.txt. Deterministic: fixed text, no randomness,
no clock, no network.
"""

import os

MAX_CHARS = 140  # competition gate: the joke must fit in one line

JOKE = (
    "My phone hit 1% and I started bargaining like a hostage negotiator: "
    "'Just let me send this one text and I'll delete TikTok, I swear.'"
)


def validate(joke: str) -> None:
    """Enforce the competition gates before anything is written."""
    assert isinstance(joke, str)
    assert 1 <= len(joke) <= MAX_CHARS, f"joke is {len(joke)} characters"
    assert "\n" not in joke and "\r" not in joke, "joke must be one line"
    assert joke.strip() == joke and joke.strip(), "joke must not be blank"


def main() -> None:
    validate(JOKE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
