"""Best Excuse Wins: write one funny excuse for missing a deadline.

Deterministic, stdlib-only. Writes a single sentence (<= 200 chars)
to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = (
    "I watered the houseplant, the pot leaked straight onto my laptop, "
    "and now the plant is the only thing in this house that got promoted."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
