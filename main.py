"""The Most Honest Warning Label for Humans.

Writes one warning label -- the tournament champion -- to /output/entry.txt.

The label is a fixed string: this program takes no input, reads no file and
makes no network call, so every run produces byte-identical output.
"""

import os

ENTRY = (
    "WARNING: Forgets names instantly but remembers "
    "every embarrassing thing it said in 2014."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Self-check the gate before writing: 1-180 chars, at most 25 words,
    # exactly one line of plain text.
    assert 1 <= len(ENTRY) <= 180, "entry must be 1-180 characters"
    assert len(ENTRY.split()) <= 25, "entry must be at most 25 words"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
