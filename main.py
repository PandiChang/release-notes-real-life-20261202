"""Print the Release Notes From Real Life entry after a quick sanity check.

The entry itself lives in ``entry.txt`` next to this script. It has to
be a single changelog-style line of 1 to 160 characters, so this
script refuses to print anything that falls outside that gate.
"""

import sys
from pathlib import Path

ENTRY_FILE = Path(__file__).with_name("entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 160


def read_entry(path=ENTRY_FILE):
    """Return the raw text stored in the entry file, decoded as UTF-8."""
    return path.read_text(encoding="utf-8")


def validate(text):
    """Return a list of problems found in ``text``; empty means it passes."""
    problems = []
    if not text.strip():
        problems.append("entry is empty or only whitespace")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        problems.append(
            "entry is %d characters long; the gate is %d-%d"
            % (len(text), MIN_LENGTH, MAX_LENGTH)
        )
    return problems


def main():
    try:
        text = read_entry()
    except OSError as exc:
        print("cannot read %s: %s" % (ENTRY_FILE.name, exc), file=sys.stderr)
        return 1

    problems = validate(text)
    if problems:
        for problem in problems:
            print("invalid entry: %s" % problem, file=sys.stderr)
        return 1

    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
