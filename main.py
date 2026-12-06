#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes a single line (at most 280 characters) to /output/entry.txt,
picking a side — AI agents — with one concrete reason.

Stdlib only. Fully deterministic: the same bytes on every run.
"""

import os

LINE = (
    "By 2027, AI agents will out-earn humans: one agent serves 10,000 "
    "customers at once, around the clock, at near-zero marginal cost "
    "\u2014 while a human serves one at a time and still needs sleep, "
    "lunch, and a salary."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    assert 1 <= len(LINE) <= 280, f"line is {len(LINE)} characters"
    assert "\n" not in LINE, "entry must be a single line"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
