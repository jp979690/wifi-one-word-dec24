#!/usr/bin/env python3
"""One Word for Your Wi-Fi Speed Right Now

Wi-Fi speed in one word: archaeological, pages load like fossils uncovered.
"""
import os

TEXT = 'Archaeological — pages load like fossils being politely uncovered.'
assert len(TEXT) + 1 <= 180


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-24: re-ran locally, output verified.
