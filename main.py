#!/usr/bin/env python3
"""Planet Earth v2.0 Patch Notes entry.

Writes the chosen patch note (see candidates.md) to /output/entry.txt.
Deterministic: no input, no randomness, no network, no clock.
"""
import os

LINE = ("Fixed: sleep now restores energy. Previously it only advanced "
        "the clock and added a crick in the neck.")


def main():
    assert 1 <= len(LINE) <= 180 and LINE.strip(), "line must pass the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
