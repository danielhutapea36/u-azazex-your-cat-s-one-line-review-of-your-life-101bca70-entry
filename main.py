#!/usr/bin/env python3
"""Your Cat's One-Line Review of Your Life Choices.

The entry writes one line to /output/entry.txt: the review a cat would
write about its human's life choices, in the cat's own voice.

The joke: the human narrates his sleep-deprived schedule as virtue --
2 a.m. is "hustle", 6 a.m. is "discipline". The cat hears the same
schedule as a shift change: the only hours the human is finally out of
the bed, so the warm spot is finally the cat's. Human priorities (career,
hours, self-improvement) are re-read through the only feline priorities
that matter -- warmth and territory. The semicolon is the pivot: the
human's framing on one side, the cat's correction on the other.

Gate: /output/entry.txt must be UTF-8 text of 1 to 199 characters, a
single line, not only whitespace. The program is deterministic: no
randomness, no network, no clock, no input files -- the same bytes on
every run.
"""

import os

LINE = (
    "He calls 2 a.m. 'hustle' and 6 a.m. 'discipline'; "
    "I call it the only shift where the warm spot on the bed "
    "is finally mine."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = LINE
    if not (1 <= len(text) <= 199):
        raise SystemExit(f"line is {len(text)} chars, outside the 1-199 gate")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise SystemExit("line must be a single line with no surrounding whitespace")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    # Read the file back and confirm the bytes on disk are exactly the
    # line above: a partial write or an encoding slip must fail loudly
    # here instead of shipping a broken entry to the judge.
    with open(OUTPUT_PATH, "rb") as handle:
        written = handle.read()
    if written != text.encode("utf-8"):
        raise SystemExit("entry.txt on disk does not match the line")
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
