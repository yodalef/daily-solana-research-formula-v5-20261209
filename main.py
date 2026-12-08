#!/usr/bin/env python3
"""Daily Solana research formula: a short loop that runs every morning."""

import os
import sys

# The entry itself: one repeatable loop, fixed times, named sources.
# Keeping the loop short is the point: a formula you actually run beats
# a thorough one you abandon after a week.
FORMULA_TEXT = (
    "07:00 UTC daily: 1) Jupiter pulls SOL price and 24h volume; "
    "Solscan lists whale moves and new mints. "
    "2) Score 0-100: trend 50, whale flow 30, fresh mints 20. "
    "Act only at 80+. "
    "3) One Discord alert per trigger, then silence repeats for 6 hours. "
    "4) 23:00 UTC review: log hit rate, shift the weights, repeat tomorrow."
)

MAX_CHARS = 600


def check_length(text, limit):
    """Refuse to write an entry that breaks the competition's limit."""
    if not text or not text.strip():
        raise ValueError("entry text must not be empty")
    if len(text) > limit:
        raise ValueError(f"entry is {len(text)} chars, over the {limit} limit")
    return len(text)


def save_entry(text, out_dir):
    """Write the formula to entry.txt inside the given output directory."""
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    return target


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    size = check_length(FORMULA_TEXT, MAX_CHARS)
    path = save_entry(FORMULA_TEXT, out_dir)
    print(f"wrote {size} characters to {path}")


if __name__ == "__main__":
    main()
