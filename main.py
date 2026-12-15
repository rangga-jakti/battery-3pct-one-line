#!/usr/bin/env python3
"""Write one line in the voice of a phone battery at its last 3%.

The verdict is an itemised receipt, not a complaint: 214 sunset
photos, 9 flashlight searches, and one text that just said k. The
list escalates from the sentimental to the trivial, and the
smallest item lands last, where it hurts most.
"""

import os
from pathlib import Path

LINE = (
    "I died for 214 sunset photos, 9 flashlight searches, "
    "and one text that just said k."
)


def validate(line: str) -> None:
    """Check the line against the brief before anything is written."""
    assert "\n" not in line, "the entry must be a single line"
    assert 1 <= len(line) <= 200, "the gate allows 1 to 200 characters"
    assert line.strip() == line and line, "no padding, no empty entry"
    assert len(line.split()) <= 25, "the brief allows 25 words or fewer"
    # The battery speaks first, already spent.
    assert line.startswith("I died for"), "battery voice opens"
    # Three counted items, escalating down to the trivial.
    assert "214 sunset photos" in line, "the sentimental item"
    assert "9 flashlight searches" in line, "the practical item"
    # The payoff lands last: one text, one letter.
    assert line.endswith("one text that just said k."), "payoff last"
    assert len(line) == 83, "the tightened final length, no drift"


def main() -> None:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
