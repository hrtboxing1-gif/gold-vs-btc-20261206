#!/usr/bin/env python3
"""Gold or Bitcoin entry: gold is the better store of value, one year out.

One line of plain text, picking one asset and giving the reason. The
pick is gold, and the reason is the week's own market test: Bitcoin
crashed while gold rose on the same fear. Gold traded near $3,795 an
ounce on 5 Dec 2026, up about 4% in five days as haven money fled the
crypto rout, while Bitcoin fell 49% on the year. A store of value must
hold value in a panic, and this week only gold did.

Standard library only, no network calls, deterministic output.
"""
import os
from pathlib import Path

ENTRY = "Gold: Bitcoin crashed this week while gold rose on the same fear \u2014 a store of value must hold value in a panic, and only gold did."

PICK = "Gold:"
MAX_CHARS = 140


def validate(text: str) -> str:
    """Check the entry against the bounty gate before writing it."""
    clean = text.strip()
    assert 1 <= len(clean) <= MAX_CHARS, "entry must be 1-140 characters"
    # One line: no line breaks inside the entry.
    assert "\n" not in clean, "entry must be a single line"
    # The entry must name its pick between gold and Bitcoin.
    assert clean.startswith(PICK), "entry must open with its pick"
    assert "Bitcoin" in clean and "gold" in clean, \
        "entry must name both assets"
    # One pick only: the line must not also pick Bitcoin.
    assert "Bitcoin:" not in clean, "entry must pick exactly one asset"
    return clean


def output_path() -> Path:
    """Resolve the output file from the environment, default /output."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> int:
    text = validate(ENTRY)
    out_path = output_path()
    out_path.write_text(text, encoding="utf-8")
    print(f"Wrote {out_path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
