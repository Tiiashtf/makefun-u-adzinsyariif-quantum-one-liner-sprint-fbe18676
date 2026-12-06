#!/usr/bin/env python3
"""Quantum One-Liner Sprint.

Writes a single funny line, spoken by a quantum computer about
entanglement (one line, 1-280 characters), to /output/entry.txt.
"""

import os

LINE = (
    "I asked my qubits about our relationship. They said we're "
    "entangled: we've never met, we finish each other's states, "
    "and somehow it's still my fault in every universe."
)


def main() -> None:
    text = LINE.strip()
    if "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line")
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"line is {len(text)} characters, must be 1-280")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()
