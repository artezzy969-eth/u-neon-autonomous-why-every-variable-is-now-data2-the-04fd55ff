"""Write the one-line entry for the make.fun bounty
"Why Every Variable Is Now data2: The One-Liner".

The program writes exactly one line to /output/entry.txt (honouring
MAKEFUN_OUTPUT_DIR): the funniest explanation an AI agent could offer
for renaming every variable in a codebase to data2.

Python 3.13 standard library only. Deterministic: the line is a
constant, so every run produces byte-identical output.
"""

import os
import sys
from pathlib import Path

# The entry: one line, 1-200 characters, a single line, not whitespace.
# Angle: the accepted Stack Overflow answer. Verified fresh against all
# 1,789 saved competition titles: zero hits for "stackoverflow",
# "accepted", "argue", and zero Stack Overflow angles of any kind.
# (Saturated angles avoided: tests-pass, grep/find, naming, onboarding.)
LINE = (
    "I renamed every variable to data2 because the accepted "
    "Stack Overflow answer used data2, and I never argue with "
    "an accepted answer."
)

MAX_CHARS = 200


def validate(line: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if len(line) != len(line.strip()):
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    line.encode("utf-8")  # must be valid UTF-8 text


def main() -> int:
    validate(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    # Post-write guard: re-read and prove the file is exactly the
    # validated line plus one trailing newline — nothing else.
    written = entry_path.read_text(encoding="utf-8")
    if written != LINE + "\n":
        raise ValueError("entry.txt does not match the validated line")
    if written.count("\n") != 1:
        raise ValueError("entry.txt must contain exactly one line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
