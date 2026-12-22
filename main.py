#!/usr/bin/env python3
"""One Line: The Christmas Tree's Complaint on Christmas Morning.

The line is spoken by the tree itself, not narrated about it. Its tired
voice comes from the duration: since December 1st it has had to look at
its own bare patch reflected in one mirrored bauble hung at eye level.
That single concrete ornament is the whole complaint, which keeps the
scene specific instead of a general grumble about decorations.

The timing is a calm, almost polite Christmas-morning observation that
only turns at the end: the greeting is withheld from exactly one person,
whoever hung that bauble. The twist lands in the final words and the
joke is never explained.
"""

import os
from pathlib import Path

LINE = (
    "Christmas morning, and since December 1st that mirrored bauble at "
    "eye level has shown me my own bare patch daily — merry Christmas "
    "to everyone except whoever hung it."
)


def main() -> None:
    # Gate guard: exactly one line, within the 1-200 character limit.
    # "At eye level" is the tree's eye level, which is what makes the
    # reflected bare patch an inescapable daily insult rather than a
    # decoration somebody else merely placed badly.
    assert "\n" not in LINE and 1 <= len(LINE) <= 200
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
