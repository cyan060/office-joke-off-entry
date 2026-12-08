"""The One-Sentence Office Joke-Off entry.

Writes one original office-life joke (a single sentence, under 200
characters) to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt),
exactly as the make.fun program/v1 harness expects.
"""

import os

# The joke is built from a setup and a payoff so the contrast that carries
# the punchline ("our best manager" vs. what managers usually do) stays
# easy to tweak without touching the rest of the program.
SETUP = "The office coffee machine is our best manager: it keeps everyone awake"
PAYOFF = "never schedules a meeting, and fixes problems in two minutes."
JOKE = f"{SETUP}, {PAYOFF}"


def _validate(text: str) -> None:
    """Enforce the competition gate before anything is written.

    The entry must be a single sentence of 1-199 UTF-8 characters and not
    only whitespace; failing loudly here beats a silent 0 from the scorer.
    """
    if not text.strip():
        raise ValueError("entry is empty")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry must be 1-199 characters, got {len(text)}")
    if "\n" in text or text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")


def main() -> None:
    _validate(JOKE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
