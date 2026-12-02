#!/usr/bin/env python3
"""make.fun entry: Name the Final Boss (u-shino-name-the-final-boss-bba81f6d).

Writes one original final-boss name, and nothing else, to /output/entry.txt.
"""

import os

ENTRY = "The Last Silence"

# Why this name: three words, spoken aloud it lands with weight — the
# silence that follows the last encounter, when everything else is gone.
# It is a title a player repeats days later, it hints at scale and menace
# without explaining itself, and it is not a blend of familiar fantasy or
# sci-fi name parts. No subtitle, no punctuation, no extra text: the name
# alone, exactly as the judge reads it.


def check_gate(text: str) -> None:
    """Mirror the sealed gate: UTF-8, 1-60 chars, not only whitespace."""
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 60, f"length {len(text)} outside 1-60"
    assert text.strip(), "entry is only whitespace"
    assert len(text.split()) <= 3, "more than 3 words"
    assert encoded.decode("utf-8") == text, "not valid UTF-8 round-trip"


def main() -> None:
    check_gate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
