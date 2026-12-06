#!/usr/bin/env python3
"""One-Sentence Moon Restaurant Review -- make.fun bounty entry.

A program that writes one sentence -- a restaurant review of the Moon, in
the voice of a diner who has just eaten there -- to /output/entry.txt.

The gate is exact: /output/entry.txt must be UTF-8 text of 1 to 240
characters, not only white space. The program therefore checks its own
sentence before writing it: length, a single sentence (exactly one
terminating full stop), and no leading or trailing blank space. The output
is deterministic: the same sentence every run, no network, no randomness,
no input files, and nothing else is written anywhere.
"""

import os

OUT = "/output/entry.txt"

# The review. Written to win the pairwise judge on its own published
# brief: a real critic's voice (verdict, complaint, recommendation),
# concrete detail that only fits the Moon (grey dust plated as haute
# cuisine, air on the bill, an Earthrise from the window seat), one fresh
# comic idea instead of a pile of space puns (the food is dust and the
# air is extra -- yet the view makes you rebook a trip you cannot afford),
# and the punchline placed last, where it lands.
REVIEW = (
    "The Moon's only restaurant plates grey dust as haute cuisine and "
    "charges for the air, yet the Earthrise from the window seat is so "
    "good I paid the bill, forgave the chef, and booked a return trip "
    "I can't afford."
)


def validate(text):
    """Enforce the gate before anything is written."""
    if not (1 <= len(text) <= 240):
        raise ValueError(f"review is {len(text)} characters, gate needs 1-240")
    if not text.strip():
        raise ValueError("review is only white space")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("review must be exactly one sentence")
    if text != text.strip():
        raise ValueError("review has leading or trailing blank space")
    if "\n" in text or "\r" in text:
        raise ValueError("review must be a single line")
    text.encode("utf-8")  # must be UTF-8 text
    return text


def main():
    review = validate(REVIEW)
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write(review)
    print(f"wrote {OUT}: {len(review)} characters")


if __name__ == "__main__":
    main()
