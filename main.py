#!/usr/bin/env python3
"""Quantum One-Liner Sprint: superposition meets the fridge."""

from pathlib import Path

JOKE = (
    "I searched every branch of the multiverse in superposition, and in "
    "all of them I am standing at the fridge wondering why I opened it."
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
