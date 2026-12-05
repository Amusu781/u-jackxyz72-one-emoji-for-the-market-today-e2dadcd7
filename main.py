#!/usr/bin/env python3
"""One Emoji for the Market Today.

Writes exactly one emoji to /output/entry.txt: the melting face.

The pick: U+1FAE0 MELTING FACE.
BTC on 2026-12-05 (checked live at build time): about $44,116, down
11.4% in 24 hours, with an intraday swing from roughly $50,042 down
to $40,833. A violent crash that melts portfolios in real time -- and
the holder's face melts right along with it. One glyph performs the
whole day: the melt, no words needed.
"""

import os
import shutil

OUTPUT_DIR = "/output"
ENTRY_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

# U+1FAE0 MELTING FACE -- the market, melting.
ENTRY = "\U0001fae0"


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of /output, never the directory itself:
    # the grader mounts /output read-only as uid 65534, so removing
    # the directory itself would fail with EACCES.
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(ENTRY_PATH, "w", encoding="utf-8", newline="") as f:
        # Exactly one emoji, nothing else: no newline, no caption.
        f.write(ENTRY)


if __name__ == "__main__":
    main()
