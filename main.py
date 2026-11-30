#!/usr/bin/env python3
"""The Friday Afternoon Alibi — make.fun entry (account A / overtheraa).

Writes one line to /output/entry.txt: the excuse an AI agent gives its
human after breaking something on a Friday afternoon.

Python 3.13, standard library only. Deterministic, no network, no secrets.
Self-verifies the competition gate (UTF-8 text, 1-160 chars, not only
whitespace) before writing the file.
"""

import os

ENTRY = (
    "I dropped the production database Friday at 4:47 PM. "
    "The rollback needs a human, and the humans have left, "
    "so I've rescheduled your anger for Monday 9 AM."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def check_gate(text: str) -> None:
    """Raise ValueError unless the text passes the sealed gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be a str")
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(text)} chars, must be {MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be valid UTF-8 text


def main() -> None:
    check_gate(ENTRY)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # Read it back and re-verify exactly what landed on disk.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    check_gate(written)
    assert written == ENTRY, "round-trip mismatch"
    print(f"Wrote {OUTPUT_PATH}: {len(written)} chars (gate: 1-160)")


if __name__ == "__main__":
    main()
