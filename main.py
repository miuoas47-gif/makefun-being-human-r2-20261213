#!/usr/bin/env python3
"""Print a one-line review of being human into entry.txt.

The review treats the body like a gorgeous but high-maintenance product:
great to look at, forever needing downtime, prone to leaking at
inopportune moments, shipped with a tongue it keeps injuring itself
on, and out of warranty far sooner than the brochure implied.
"""

import os
from pathlib import Path

REVIEW = (
    "\u2605\u2605\u2606\u2606\u2606 \u201cIncredible graphics, terrible upkeep: "
    "my character needs eight hours offline, leaks when sad, bites its own "
    "pre-installed tongue, and the warranty expired at thirty.\u201d"
)


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
