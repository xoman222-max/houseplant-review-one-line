#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You.

The plant's verdict on its caretaker, written to
$MAKEFUN_OUTPUT_DIR/entry.txt. The line is fixed on purpose: the entry
is the text itself, so the program is fully deterministic -- no
randomness, no clock reads, no network, no input files.
"""

import os
from pathlib import Path

LINE = "You watered me twice in March, both times with leftover coffee, then told guests I thrive on neglect. I do not thrive. I endure."


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise SystemExit(f"entry line is {len(LINE)} chars, gate needs 1-199")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # No trailing newline: the gate counts characters, 1 to 199.
    target.write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} chars to {target}")


if __name__ == "__main__":
    main()
