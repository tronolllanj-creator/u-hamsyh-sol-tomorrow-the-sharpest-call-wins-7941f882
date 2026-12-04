#!/usr/bin/env python3
"""SOL Tomorrow entry: write the price call to /output/entry.txt.

Deterministic and self-contained: the call text is baked in, no network,
no clock, no randomness. The grader runs this program in a sandbox with
no network; it writes one text file, 1-300 characters, and exits 0.
"""

import os

CALL = (
    "SOL will slide to $62.00-$63.50 tomorrow as weak 30-day momentum (-29%) and a failed test of the $70 resistance drive aggressive capital outflows. Invalidation occurs if SOL breaks above $70.56."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(CALL) <= 300, "call must pass the 1-300 character gate"
    with open(path, "w", encoding="utf-8") as f:
        f.write(CALL)
    print("wrote %s (%d chars)" % (path, len(CALL)))


if __name__ == "__main__":
    main()
