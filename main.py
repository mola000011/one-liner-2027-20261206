"""One Line, 2027 — make.fun entry.

The program writes a single bold sentence predicting Bitcoin in 2027
to $MAKEFUN_OUTPUT_DIR/entry.txt (the grader mounts /output there).
Standard library only: the grader image has no third-party packages.
"""

import os
import sys

ENTRY = (
    "Bitcoin passes $250,000 in 2027, and the experts who called "
    "$40,000 the top will call $250,000 a bubble from the same chairs."
)


def output_dir():
    """Return the directory the grader wants the entry written to."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()


def main():
    text = ENTRY.strip()
    if not 1 <= len(text) <= 200:
        print(f"entry is {len(text)} characters, must be 1-200", file=sys.stderr)
        return 1
    path = os.path.join(output_dir(), "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
