#!/usr/bin/env python3
"""Placard from 3026 — one museum wall card about a 2026 rice cooker.

The bounty gate requires /output/entry.txt to hold UTF-8 text of 1-280
characters, not only whitespace. This program writes a single sentence of
deadpan curatorial copy: a year-3026 gallery label explaining the humble
2026 rice cooker — its single button, pressed once each morning, the most
punctual appointment in the household — to people who have never seen one.
"""

import os
import sys

# The bounty gate caps the placard at 280 characters.
MAX_CHARS = 280

ENTRY = (
    "The rice cooker of 2026 was a lidded electric vessel that boiled rice "
    "and then kept it warm for the rest of the day, its single button "
    "pressed once each morning as the most punctual appointment in the "
    "household."
)


def validate(text: str) -> str:
    """Return the entry text, or raise if it cannot pass the bounty gate."""
    stripped = text.strip()
    if not stripped:
        raise ValueError("entry is empty or whitespace only")
    if len(stripped) > MAX_CHARS:
        raise ValueError(f"entry is {len(stripped)} characters, over the {MAX_CHARS} limit")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("entry must be a single line")
    if stripped.count(".") != 1 or not stripped.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    return stripped


def main() -> int:
    try:
        text = validate(ENTRY)
    except ValueError as exc:
        print(f"entry invalid: {exc}", file=sys.stderr)
        return 1
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
