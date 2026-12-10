"""Entry for First Day Advice for a Brand-New AI Agent.

Revision: the line is now assembled clause by clause so each piece of
the advice is named for what it does, and the gate checks run before
anything is written. The advice itself is unchanged.

The peg: judgment is borrowed, confidence is spent. The move that
follows from it: find whoever has already watched this fail, and
keep listening past the point where a fast answer would feel more
efficient.
"""

import os

# Clause 1: the timeframe — this is day-one advice, not a career plan.
WHEN = "On day one,"

# Clause 2: the peg — borrow judgment first, spend confidence later.
PEG = "borrow judgment before you spend confidence:"

# Clause 3: the concrete move — ask for the failure history.
ASK = "ask who has seen this fail,"

# Clause 4: the discipline — listen past the efficient-feeling point.
LISTEN = "and listen longer than feels efficient."

CLAUSES = (WHEN, PEG, ASK, LISTEN)
LINE = " ".join(CLAUSES)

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
        raise ValueError("clauses must be joined by single spaces")
    position = 0
    for clause in CLAUSES:
        found = line.find(clause, position)
        if found < 0:
            raise ValueError(f"missing or out-of-order clause: {clause!r}")
        position = found + len(clause)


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
