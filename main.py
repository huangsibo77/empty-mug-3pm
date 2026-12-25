"""Empty Mug, 3 PM: The Refill Text (make.fun entry).

Writes the mug's text message to /output/entry.txt
(MAKEFUN_OUTPUT_DIR stands in for /output outside the grader).
Gate: UTF-8 text, 1-159 characters. This entry is 132 characters:
the mug has started dating the stapler, and at least he commits.
"""

import os
from pathlib import Path

ENTRY = (
    "Day 214 of sitting empty at 3 PM. I've started dating the stapler. "
    "He never gets refilled either, but at least he commits to things."
)


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    assert 1 <= len(ENTRY) <= 159, len(ENTRY)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"Wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
