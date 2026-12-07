#!/usr/bin/env python3
"""One Line, One Excuse — entry program.

Writes a single funny sentence excusing another delay at a game studio
to <output_dir>/entry.txt, where <output_dir> is $MAKEFUN_OUTPUT_DIR
or /output by default. No network access, no model calls, no randomness:
the output is a fixed string, so every run is byte-identical.
"""

import os
import sys

SENTENCE = (
    "We regret to announce another delay, as the final boss we "
    "accidentally gave access to the production calendar keeps "
    "moving launch day to 'never, mortal.'"
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
