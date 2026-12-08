"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke (a single sentence, under 200
characters) to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt),
exactly as the make.fun program/v1 harness expects.
"""

import os

JOKE = (
    "The office coffee machine is our best manager: it keeps everyone "
    "awake, never schedules a meeting, and fixes problems in two minutes."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
