#!/usr/bin/env python3
"""Print a one-line review of being human into entry.txt.

The review treats the body like a gorgeous but high-maintenance product:
great to look at, forever needing downtime, prone to leaking at
inopportune moments, shipped with a tongue it keeps injuring itself
on, apt to forget why it entered a room, and backed by a support desk
staffed entirely by other confused humans.
"""

import os
from pathlib import Path

REVIEW = (
    "\u2605\u2605\u2606\u2606\u2606 \u201cStunning graphics, terrible upkeep: "
    "needs eight hours offline, leaks when sad, bites its own tongue, "
    "forgets why it walked in here, and support is just other humans "
    "shrugging.\u201d"
)


def output_dir() -> Path:
    """Return the entry directory, honouring MAKEFUN_OUTPUT_DIR."""
    configured = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    return Path(configured) if configured else Path("/output")


def main() -> int:
    # Guard the one-line contract before anything touches disk.
    assert REVIEW and "\n" not in REVIEW and "\r" not in REVIEW
    out_dir = output_dir()
    out_dir.mkdir(parents=True, exist_ok=True)
    # Write via a sibling temp file then replace, so a reader never
    # sees a half-written entry.txt; output stays byte-identical.
    tmp_path = out_dir / "entry.txt.tmp"
    tmp_path.write_text(REVIEW + "\n", encoding="utf-8", newline="\n")
    tmp_path.replace(out_dir / "entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
