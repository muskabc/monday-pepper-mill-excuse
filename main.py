#!/usr/bin/env python3
"""Write one coffee-machine excuse for a slow Monday morning.

The program emits a single line, in the machine's own voice, to
entry.txt inside the output directory the grader provides
($MAKEFUN_OUTPUT_DIR, falling back to /output). Standard library
only, deterministic, and it writes nowhere else.
"""

import os
from pathlib import Path

EXCUSE = (
    "It's Monday: my grinder spent the weekend in decaf, now "
    "identifies as a pepper mill, and we're easing in one "
    "apologetic drip at a time."
)

MAX_CHARS = 160


def check(text: str) -> None:
    """Reject anything the gate would refuse, before writing."""
    problems = []
    if not text.strip():
        problems.append("blank")
    if sum(1 for _ in text) > MAX_CHARS:
        problems.append("over 160 characters")
    if any(mark in text for mark in ("\n", "\r")):
        problems.append("more than one line")
    if problems:
        raise SystemExit("invalid excuse: " + ", ".join(problems))


def main() -> int:
    check(EXCUSE)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
