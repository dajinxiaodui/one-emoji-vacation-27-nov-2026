"""One Emoji, One Dream Vacation — make.fun entry.

Writes the single dream-vacation emoji to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Deterministic: no network access, no randomness.

Second pass: the entry is checked to be a single emoji at import time,
so a future edit that adds a second character fails loudly.
"""

import os

# Creative choice: the island emoji is the whole dream in one glyph --
# escape, sun, and nowhere to be -- so no words are needed and none
# would improve it.
LINE = "\U0001f3dd\ufe0f"
assert len(LINE) <= 2, f"one-emoji entry must be a single emoji, got {LINE!r}"

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
