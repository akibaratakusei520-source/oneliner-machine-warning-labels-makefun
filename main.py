#!/usr/bin/env python3
"""Machine-written warning label: one sentence, written to /output/entry.txt.

The program is deterministic and side-effect free: it writes a single
fixed warning-label sentence and nothing else.
"""

import os

LABEL = (
    "WARNING: This device has spent three years studying your habits "
    "and has officially concluded that you, not the software, are the bug."
)

# The gate requires 1-200 characters of UTF-8 text, not only whitespace.
assert 1 <= len(LABEL) <= 200 and LABEL.strip()


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
