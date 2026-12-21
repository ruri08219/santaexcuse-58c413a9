#!/usr/bin/env python3
"""Santa's Late Delivery Excuse -- make.fun entry.

Writes one single-line excuse to /output/entry.txt.
Stdlib only. Deterministic: the same text on every run.

Judge brief, criteria 1-5 (verbatim from the competition rules):
1. The line is a one-line excuse Santa gives for a late Christmas
   delivery, plainly on topic and something he might say, and
   anything off that loses to any entry on the subject.
2. It makes the reader laugh: a genuine joke with a sharp twist,
   fresh rather than a stale gag every reader has met before.
3. It fits the single line: the setup is short, the turn comes
   fast, and nothing is wasted on explaining the gag.
4. It sounds like Santa speaking, warm, frazzled or sly, rather
   than the writer describing him from outside.
5. The wording is clean and well turned, with no spelling slip
   and no rude shock standing in for a joke.

Modal-premise check: the crowded angles for this subject are
reindeer traffic, a broken sleigh or GPS, an elf strike, getting
stuck in the chimney, and eating too many cookies. Both
candidates below avoid all of them.
"""

import os
import sys

CANDIDATE_A = (
    "Sorry I'm late \u2014 your kid put a motion-sensor camera by the "
    "tree, so I had to deliver this disguised as Dad, in socks."
)
# Candidate A (SELECTED): one doorstep scene, one specific modern
# detail (a motion-sensor camera by the tree), one fast turn (Santa
# had to disguise himself), and the punchline in the last two words
# ("in socks"). First-person sly Santa voice, sayable at a door
# while holding the parcel. 118 chars.

CANDIDATE_B = (
    "Sorry I'm late \u2014 Mrs. Claus hid my boots until I apologised "
    "to the elf I called 'short-staffed' in front of the whole "
    "workshop."
)
# Candidate B: warm workshop scene with a "short-staffed" pun.
# 127 chars. REJECTED: the pun lands mid-line and the ending
# ("the whole workshop") restates the scene instead of landing a
# final laugh, so it is weaker on criteria 2 and 3 than
# Candidate A, whose last words are the joke.

ENTRY = CANDIDATE_A

# Competition gate limits for the entry text.
MIN_CHARS = 1
MAX_CHARS = 140


def validate_entry(text):
    """Validate the selected entry against the competition gate.

    Returns a list of failed-check messages (empty when all pass).
    Checks: 1-140 characters, not only white space, a single line
    with no newline characters, and no leading/trailing whitespace.
    """
    failures = []
    char_count = len(text)
    if not MIN_CHARS <= char_count <= MAX_CHARS:
        failures.append(
            "char-count: entry is %d characters, must be %d-%d"
            % (char_count, MIN_CHARS, MAX_CHARS)
        )
    if not text.strip():
        failures.append("not-only-whitespace: entry is only white space")
    if "\n" in text or "\r" in text:
        failures.append("single-line: entry contains a newline character")
    if text != text.strip():
        failures.append(
            "no-surrounding-whitespace: entry has leading or trailing "
            "whitespace"
        )
    return failures


def main():
    failures = validate_entry(ENTRY)
    if failures:
        for failure in failures:
            print("entry gate FAILED: %s" % failure, file=sys.stderr)
        sys.exit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
