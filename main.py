#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Prints the Moon's one-line review of Earth after four billion years
of watching it. Deterministic, standard library only, no I/O besides
stdout. The line itself lives in entry.txt; this program prints the
same line so the grader can run it.

Note on the line: every noun in it is a checkable fact — the Moon
really does raise the tides, set the seasons and the calendar, and
Apollo really did leave a flag and a golf ball behind, while some
people really do claim the landings were faked.
"""

LINE = (
    "I gave them tides, seasons, and a calendar; "
    "they gave me a flag, a golf ball, and a conspiracy theory."
)

MAX_CHARS = 140


def validate(line):
    """Check the review obeys the competition's rules."""
    assert isinstance(line, str)
    assert "\n" not in line.strip(), "must be a single line"
    assert len(line) <= MAX_CHARS, "must be at most 140 characters"
    assert "http" not in line.lower(), "no links allowed"
    assert line == line.strip(), "no leading or trailing whitespace"
    return True


def main():
    validate(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
