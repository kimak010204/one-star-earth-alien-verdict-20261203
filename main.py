#!/usr/bin/env python3
"""One-Star Earth: An Alien's Verdict.

Prints a disappointed alien tourist's one-star review of Earth and
writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
Stdlib only, deterministic, no network.
"""

import os

ENTRY_TEXT = (
    "The hotel charged me for the air in a bottle, then apologised "
    "that the free air outside was barely breathable. "
    "One star \u2014 would not reincarnate here."
)


def validate_entry(text: str) -> None:
    """Guard the gate: UTF-8, 1-250 chars, no surrounding whitespace,
    at most two sentences."""
    assert 1 <= len(text) <= 250, "entry must be 1-250 characters"
    assert text == text.strip(), "entry must not have surrounding whitespace"
    sentences = [s for s in text.split(". ") if s]
    assert len(sentences) <= 2, "entry must be at most two sentences"


OUTPUT_FILENAME = "entry.txt"


def main() -> None:
    """Validate the review, write it to the output dir, print it."""
    validate_entry(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY_TEXT)
    print(ENTRY_TEXT)


if __name__ == "__main__":
    main()
