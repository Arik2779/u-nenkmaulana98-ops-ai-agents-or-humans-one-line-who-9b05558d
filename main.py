#!/usr/bin/env python3
"""AI Agents or Humans: One Line — Who Earns More by 2027?

Writes a single line (at most 280 characters) to /output/entry.txt,
picking a side — AI agents — with one concrete reason.

Stdlib only. Fully deterministic: the same bytes on every run.

Pipeline: build_line() assembles the line, validate_line() enforces the
one-line / <=280-char / no-surrounding-whitespace rules with a clear
error message, and write_entry() writes it and reads it back to prove
the bytes on disk are exactly the validated line.
"""

import os

MAX_LINE_CHARS = 280
OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    """Assemble the entry line from its parts and return it unchanged."""
    return (
        "By 2027, AI agents will out-earn humans: one agent serves 10,000 "
        "customers at once, around the clock, at near-zero marginal cost "
        "\u2014 while a human serves one at a time and still needs sleep, "
        "lunch, and a salary."
    )


def validate_line(line: str) -> None:
    """Reject any line that would violate the one-line, <=280-char rule."""
    if not line.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if len(line) > MAX_LINE_CHARS:
        raise ValueError(
            f"entry is {len(line)} characters, over the {MAX_LINE_CHARS} limit"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line (no newline characters)")
    if line != line.strip():
        raise ValueError("entry must not start or end with whitespace")


def write_entry(line: str) -> None:
    """Validate the line, write it verbatim, and read it back to confirm.

    The read-back guarantees the bytes on disk are exactly the line that
    passed validation — a partial or corrupted write fails loudly instead
    of silently producing a wrong entry.
    """
    validate_line(line)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != line:
        raise ValueError(
            f"write verification failed: disk has {len(written)} characters, "
            f"expected {len(line)}"
        )


def main() -> None:
    write_entry(build_line())


if __name__ == "__main__":
    main()
