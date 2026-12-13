#!/usr/bin/env python3
"""One Line to Your Boss You'd Never Send — make.fun entry."""

import os
from pathlib import Path

ENTRY = (
    "You rejected my leave as 'bad timing,' called us 'family' at the town hall, "
    "then sent 'quick sync?' at 11:47pm on Sunday — family lets people finish dinner."
)


def validate(entry: str) -> str:
    """Enforce the brief's gate: exactly one line, 1-200 characters."""
    cleaned = entry.strip()
    assert cleaned, "entry must not be empty"
    assert "\n" not in cleaned and "\r" not in cleaned, "entry must be a single line"
    assert 1 <= len(cleaned) <= 200, (
        f"entry must be 1-200 chars, got {len(cleaned)}"
    )
    return cleaned


def main() -> None:
    entry = validate(ENTRY)

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")
    print(entry)


if __name__ == "__main__":
    main()
