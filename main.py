#!/usr/bin/env python3
"""Entry writer for the funniest 2030 prediction in one line."""

import os
from pathlib import Path

ENTRY_TEXT = "In 2030, my fridge orders milk, my car books its own service, and Mum still calls every Sunday at 7 to ask if I've eaten — and doesn't believe me."


def output_path() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output/entry.txt")
    if raw.endswith(".txt"):
        return Path(raw)
    return Path(raw) / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT + "\n", encoding="utf-8")
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
