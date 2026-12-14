#!/usr/bin/env python3
"""Write one line in the voice of a phone battery at its last 3%.

The verdict is an audit, not a complaint: the battery spent its whole
charge on 214 sunset photos the owner never looked at again, and it
keeps the receipt. One specific, recognisable detail does the work.
"""

import os
from pathlib import Path

LINE = (
    "Three percent left. You spent me on 214 photos of a sunset "
    "you never looked at again."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 200, "the gate allows 1 to 200 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    assert len(line.split()) <= 25, "the brief allows 25 words or fewer"
    # The battery speaks first, already at its last 3%.
    assert line.startswith("Three percent left."), "battery voice opens"
    # One counted, everyday detail carries the whole accusation.
    assert "214 photos of a sunset" in line, "the specific detail"
    # The payoff lands last: the photos were never even revisited.
    assert line.endswith("you never looked at again."), "payoff last"
    assert len(line) == 85, "the tightened final length, no drift"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
