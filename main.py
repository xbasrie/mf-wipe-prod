#!/usr/bin/env python3
"""Entry for make.fun: The Excuse You Blurt Out After Wiping Production.

Writes a single one-line excuse to <output dir>/entry.txt.
The output directory comes from MAKEFUN_OUTPUT_DIR, defaulting to /output.
"""

import os

LINE = (
    "That DROP TABLE was for staging -- prod was one tab over "
    "and, honestly, the two tabs looked identical."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140:
        raise SystemExit("line must be 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    # The file itself is world-readable; the output directory is never touched.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
