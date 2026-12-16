#!/usr/bin/env python3
"""The Funniest One-Line Text From Your Cat at 3 A.M.."""
from pathlib import Path

TEXT = "3AM. Bowl's half full, which is empty under cat law. The appeal will be heard on your face."


def emit() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    emit()
