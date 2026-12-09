#!/usr/bin/env python3
"""Best Excuse Wins -- one-line deadline excuse writer.

Writes a single sentence -- the funniest excuse for missing a deadline --
to ``$MAKEFUN_OUTPUT_DIR/entry.txt`` (falling back to ``/output``).

The line is assembled from three beats, each carrying its own piece of the
joke: the setup names an unlikely culprit, the middle escalates it into a
scene, and the final clause lands the understatement. The whole line is
checked against the bounty gate (1-140 characters, one sentence) before
anything is written, so the file the judge reads is exactly the line below.
The program is fully deterministic: same input, same bytes, every run.
"""

import os
import sys

# The line: a neighbour's parrot impersonates the author to the boss.
SETUP = "My neighbour's parrot learned my ringtone"
MIDDLE = "answered my 9am call"
PUNCH = "told my boss I was unavailable indefinitely in my own voice"

MAX_CHARS = 140


def build_line() -> str:
    """Join the three beats into one sentence."""
    return f"{SETUP}, {MIDDLE}, and {PUNCH}."


def check_line(line: str) -> str | None:
    """Return an error string when the line breaks the gate, else None."""
    if not 1 <= len(line) <= MAX_CHARS:
        return f"line is {len(line)} chars, gate is 1-{MAX_CHARS}"
    if line.count(".") != 1 or not line.endswith("."):
        return "line must be exactly one sentence"
    return None


def main() -> int:
    line = build_line()
    error = check_line(line)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    # Read the file back and refuse to exit cleanly unless it is byte-for-byte
    # the line we built: the judge reads exactly these bytes, no trailing
    # newline, no encoding surprise.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != line:
            print("entry.txt does not match the built line", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
