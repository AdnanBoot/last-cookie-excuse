#!/usr/bin/env python3
"""Last Cookie Excuse: write one funny one-line excuse to /output/entry.txt.

Stdlib only, deterministic: the same line on every run.
"""

from pathlib import Path

EXCUSE = "It looked at me like it knew about my New Year's resolution, so I ate the evidence."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 120, f"excuse must be 1-120 chars, got {len(line)}"
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(line, encoding="utf-8")
    # Read back and verify: the gate refuses anything but the exact line.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == line, "output mismatch after write"


if __name__ == "__main__":
    main()
