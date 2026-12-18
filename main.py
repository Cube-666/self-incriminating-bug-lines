#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line.

Setup and escalation are kept separate so the confession is easy to
audit: an indignant password complaint, then the reporter's own
plainly self-defeating handling of the only backup. The line is
checked against the gate (one line, at most 200 characters) and
written as UTF-8 to /output/entry.txt; a path argument or ENTRY_OUT
overrides the destination for local previews.
"""
import os
import sys
from pathlib import Path

MAX_CHARS = 200
OPENING = "URGENT: App forgot my password"
ESCALATION = (
    "after I changed it at 3 a.m. to something 'unforgettable,' "
    "stuck it to my monitor, then fed the sticky note to the shredder for security."
)


def build_line():
    return f"{OPENING} {ESCALATION}"


def validate(line):
    assert line.strip() and line == line.strip()
    assert "\n" not in line and "\r" not in line
    assert 1 <= len(line) <= MAX_CHARS, f"{len(line)} chars > {MAX_CHARS}"
    return line


def main(argv=None):
    args = sys.argv if argv is None else argv
    line = validate(build_line())
    out = Path(args[1]) if len(args) > 1 else Path(
        os.environ.get("ENTRY_OUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    print(line)
    print(f"({len(line)} characters -> {out})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
