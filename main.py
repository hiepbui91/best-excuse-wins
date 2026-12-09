#!/usr/bin/env python3
"""Best Excuse Wins — make.fun entry (program/v1).

Writes one single-sentence excuse for missing a deadline to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt).
"""

import os

# The line: the deadline runs away, gets chased, and escalates legally.
# Specific, sayable out loud, with a sharp turn at the end — and tight.
# One sentence, no trailing newline: the sealed gate counts 1–140 chars.
LINE = "The deadline moved, I chased it, and then it filed a restraining order."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
