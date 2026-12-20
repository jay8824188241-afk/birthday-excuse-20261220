#!/usr/bin/env python3
"""Write a one-line birthday excuse, checked like a tiny calendar audit."""

import sys
from pathlib import Path

# Draft excuse, kept as separate beats so the audit can inspect the whole line.
OPENING = "I did remember at 3 a.m.—"
MIDDLE = "I bought you a gift in my dream,"
ENDING = "then woke up hurt that you never thanked me for it."

MAX_CHARS = 200
DEFAULT_DESTINATION = Path("/output/entry.txt")


def compose() -> str:
    # The em dash hugs the next beat; the final beat gets a normal space.
    return f"{OPENING}{MIDDLE} {ENDING}"


def audit(line: str) -> None:
    """Fail loudly if the excuse would trip the one-line gate."""
    if not line.strip():
        raise ValueError("excuse must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse must be 1-{MAX_CHARS} characters, got {len(line)}")
    if len(line.split()) < 5:
        raise ValueError("excuse is too thin to sound human")


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else DEFAULT_DESTINATION
    line = compose()
    audit(line)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
