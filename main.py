"""Entry for First Day Advice for a Brand-New AI Agent.

The advice is built from two beats. First the peg a new agent can
hold on to: judgment is borrowed, confidence is spent. Then the
concrete first-day move that follows from it: find whoever has
already watched this fail, and keep listening past the point where
a fast answer would feel more efficient.
"""

import os

# Beat one: the contrast the whole line hangs on.
PEG = "On day one, borrow judgment before you spend confidence:"

# Beat two: the action — ask for the failure history, then listen.
MOVE = "ask who has seen this fail, and listen longer than feels efficient."

LINE = f"{PEG} {MOVE}"
OUTPUT_PATH = "/output/entry.txt"
MIN_LENGTH = 1
MAX_LENGTH = 140


def validate_line(line: str) -> None:
    """Reject anything outside the 1-140 character single-line gate."""
    if not MIN_LENGTH <= len(line) <= MAX_LENGTH:
        raise ValueError(f"line length {len(line)} outside the gate")
    if line != line.strip():
        raise ValueError("line must not have edge whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on a single line")
    if "  " in line:
        raise ValueError("beats must be joined by a single space")
    for beat in (PEG, MOVE):
        if beat not in line:
            raise ValueError(f"missing beat: {beat!r}")


def write_entry(path: str = OUTPUT_PATH) -> None:
    """Validate the line, then write it with no trailing newline."""
    validate_line(LINE)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
