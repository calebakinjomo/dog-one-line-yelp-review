#!/usr/bin/env python3
"""A dog's one-line Yelp review of the vacuum cleaner.

The review is assembled procedurally at runtime from its fixed parts:
a setup, a star rating, and a punchline. Deterministic, no network,
no randomness. The program writes exactly one line to /output/entry.txt.
"""

import os

SETUP = "The vacuum ate my ball, screamed at me for ten minutes, then hid in the closet."
RATING = "Five stars"
PUNCHLINE = "the loudest toy in the house, and it never asks me to share."


def build_review() -> str:
    return f"{SETUP} {RATING} \u2014 {PUNCHLINE}"


def main() -> None:
    review = build_review()
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the file holds exactly one line.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(review)


if __name__ == "__main__":
    main()
