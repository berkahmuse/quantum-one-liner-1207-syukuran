#!/usr/bin/env python3
"""Quantum One-Liner Sprint: superposition meets the fridge."""

from pathlib import Path

JOKE = (
    "I checked every possible future in superposition, and in all of them "
    "I still forgot why I opened the fridge."
)


class Entry:
    def __init__(self, text: str) -> None:
        assert 1 <= len(text) <= 280 and text.strip()
        self.text = text

    def save(self, target: Path) -> None:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(self.text.encode("utf-8"))


if __name__ == "__main__":
    Entry(JOKE).save(Path("/output/entry.txt"))
