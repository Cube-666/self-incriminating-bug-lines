#!/usr/bin/env python3
"""Write one self-incriminating software bug-report subject line.

The joke is assembled from its setup and escalation so the final line
stays easy to audit: an indignant complaint, followed by the reporter's
own plainly self-defeating actions.
"""

import os
import sys
from pathlib import Path


DEFAULT_OUTPUT = Path("/output/entry.txt")

# The reporter blames the app, then immediately confesses to destroying
# the only record of the new password in the name of security.
OPENING = "URGENT: App forgot my password"
ESCALATION = (
    "after I changed it to something 'unforgettable,' "
    "wrote it on a sticky note, then shredded the note for security."
)


def build_line() -> str:
    """Assemble the single bug-report subject line."""
    return f"{OPENING} {ESCALATION}"


def validate_line(line: str) -> None:
    """Check the entry constraints before anything is written."""
    assert line.strip(), "entry must not be only whitespace"
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"


def resolve_output(argv: list[str]) -> Path:
    """Use argv[1], then ENTRY_OUT, then the required default path."""
    if len(argv) > 1:
        return Path(argv[1])
    return Path(os.environ.get("ENTRY_OUT", DEFAULT_OUTPUT))


def main(argv: list[str] | None = None) -> int:
    args = sys.argv if argv is None else argv
    line = build_line()
    validate_line(line)

    output = resolve_output(args)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")

    print(line)
    print(f"({len(line)} characters -> {output})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
