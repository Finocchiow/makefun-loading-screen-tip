#!/usr/bin/env python3
"""Entry for: Funniest Loading Screen Tip for Real Life Wins.

Writes one loading-screen tip for real life to entry.txt.
The line was locked by team peer review: a concrete, photographable
moment (losing to a fitted sheet) with a callback punchline
("hiding corners" returns as the definition of adulthood).
"""

import os
from pathlib import Path

LINE = (
    "Tip: fold the fitted sheet badly, hide the corners, and move on; "
    "adulthood is mostly hiding corners."
)


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    if Path("/output").is_dir():
        return Path("/output")
    return Path("output")


def main() -> None:
    assert "\n" not in LINE, "entry must be one line"
    words = LINE.split()
    assert 1 <= len(words) <= 25, f"entry must be at most 25 words, got {len(words)}"
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
