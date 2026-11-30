#!/usr/bin/env python3
"""The Funniest Gym Excuse -- writes one line to the output file.

Output resolution, in order:
  1. $ENTRY_OUT (a directory -> <dir>/entry.txt, a file -> that file)
  2. $MAKEFUN_OUTPUT_DIR -> <dir>/entry.txt
  3. /output/entry.txt
  4. ./entry.txt (last resort)
"""

import os

ENTRY = "Skipping the gym today \u2014 my smartwatch just gave me a gold medal for 'Most Impressive Nap,' and I refuse to argue with science."


def resolve_output_path():
    """Pick the output path from the environment, per the resolver rules."""
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    return "/output/entry.txt"


def write_entry(path):
    """Write the entry text exactly (no trailing newline), creating
    the parent directory when needed."""
    parent = os.path.dirname(path)
    if parent:
        try:
            os.makedirs(parent, exist_ok=True)
        except OSError:
            pass
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main():
    candidates = [resolve_output_path(), "entry.txt"]
    for path in candidates:
        try:
            write_entry(path)
            return
        except OSError:
            continue


if __name__ == "__main__":
    main()
