#!/usr/bin/env python3
"""The Meeting That Should Have Been One Line.

Writes the single sentence that could have replaced an entire
pointless meeting to /output/entry.txt.

The line is written fresh and deterministically: no input, no
network, no randomness. The sentence itself does the whole
meeting's work -- it cancels the meeting and is, at once, the
agenda, the discussion, and the minutes.
"""

import os

LINE = (
    "This meeting is cancelled: this sentence was the agenda, "
    "the discussion, and the minutes."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Gate guard: the entry must be one line of 1 to 200 characters,
    # and it must not be only white space.
    assert 1 <= len(LINE) <= 200, "entry must be 1-200 characters"
    assert LINE.strip(), "entry must not be only white space"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
