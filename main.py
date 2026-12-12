"""Funniest Loading Screen Tip for Real Life Wins — make.fun entry.

Writes one loading screen tip for surviving everyday adult life (a single
sentence of at most 25 words) to /output/entry.txt, falling back to a local
output/ folder when /output is absent.
"""

import os

TIP = (
    "Tip: fold the fitted sheet badly, hide the corners, and move on; "
    "adulthood is mostly hiding corners."
)


def main():
    words = TIP.split()
    assert 1 <= len(words) <= 25, f"tip is {len(words)} words, gate is 1-25"
    assert "\n" not in TIP
    assert TIP == TIP.strip()
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TIP)


if __name__ == "__main__":
    main()
