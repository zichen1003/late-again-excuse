#!/usr/bin/env python3
"""One-line excuse for being late, blaming an ambitious elevator.

Revision: the setup stays mundane -- an elevator stopping
everywhere is something everyone has endured -- but it now shows
the behaviour instead of just naming it: doors opening on all nine
floors, and waiting. That pause is what sells the motive in the
turn: it was not slow, it was campaigning, and it needed the votes.
The whole line stays inside the contest's 160-character gate.
"""

import os
from pathlib import Path

SETUP = (
    "Sorry I'm late — the elevator stopped on all nine floors, "
    "opened its doors, and waited,"
)
# "every single" is the emphasis the excuse needs: no floor could
# be skipped, which is exactly why it took so long.
PUNCHLINE = "like it was campaigning for mayor and needed every single vote."

LINE = f"{SETUP} {PUNCHLINE}"

# The gate: UTF-8 text of 1 to 160 characters, one funny line.
MAX_CHARS = 160


def validate(line: str) -> str:
    """Fail loudly rather than write an entry the gate would reject."""
    if not line.strip():
        raise ValueError("entry is empty")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is {MAX_CHARS}")
    return line


def write_entry(line: str) -> Path:
    """Write to /output/entry.txt, with a local fallback.

    OUTPUT_PATH overrides the destination for local testing. If the
    default /output location is not writable (running outside the
    harness), fall back to ./output/entry.txt instead of crashing.
    """
    override = os.environ.get("OUTPUT_PATH")
    candidates = [Path(override)] if override else [
        Path("/output/entry.txt"),
        Path("output/entry.txt"),
    ]
    last_error: OSError | None = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(line, encoding="utf-8")
            return target
        except OSError as exc:  # try the next candidate, if any
            last_error = exc
    raise last_error  # type: ignore[misc]


def main() -> None:
    line = validate(LINE)
    write_entry(line)
    print(line)


if __name__ == "__main__":
    main()
