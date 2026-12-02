#!/usr/bin/env python3
"""The Houseplant's Complaint, One Line.

A thirsty houseplant finally texts its owner after a week without
water. The program prints the plant's complaint -- one line, ten
words, exactly as it would appear on the owner's phone -- to stdout,
and writes the same line to line.txt in the output directory.

The output is fully deterministic: a fixed string, no clock, no
randomness, no network, no input read.
"""

import os
import sys

LINE = "You call me low-maintenance because you've never once watered me."

# The bounty caps an entry at a single line of at most 20 words.
# Fail loudly rather than ever emit a line that breaks the cap.
assert len(LINE.split()) <= 20, "line exceeds the 20-word cap"
assert "\n" not in LINE, "line must be a single line"


def main() -> int:
    # The line, exactly as it appears on the owner's phone.
    sys.stdout.write(LINE + "\n")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "line.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(LINE + "\n")
        os.chmod(path, 0o644)
    except OSError:
        # stdout already carries the line; a missing or unwritable
        # output directory must not fail the run.
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
