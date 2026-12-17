#!/usr/bin/env python3
"""Write the pillow's midnight text to entry.txt."""
import os
from pathlib import Path

LINE = "u up? third flip tonight. gerald the drool puddle is back under your cheek and he's cold now."


def check(text: str) -> None:
    assert isinstance(text, str)
    assert 1 <= len(text) <= 140, f"length {len(text)} out of range 1-140"
    assert "\n" not in text and "\r" not in text, "must be a single line"
    assert text.endswith("."), "must end with a period"
    assert text.strip(), "must contain non-whitespace"
    text.encode("utf-8")  # UTF-8 encodable


def main() -> None:
    check(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes(LINE.encode("utf-8"))
    read_back = out_path.read_bytes().decode("utf-8")
    check(read_back)
    assert read_back == LINE
    print(f"entry.txt written: {len(LINE)} characters")


if __name__ == "__main__":
    main()
