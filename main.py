"""Session-expired one-liner entry for make.fun competition
u-azazex-your-session-has-expired-the-one-line-6bbcc24e.

The entry is a single funny, painful rewrite of the
"your session has expired, please log in again" notice. This program
writes that one line to /output/entry.txt, using only the Python
standard library, so it runs in make.fun's sandbox with no network
and nothing installed.

Run locally:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
In the sandbox MAKEFUN_OUTPUT_DIR is unset and /output is used.
"""

import os
import sys

LINE = (
    "Your session has expired. Please log in again \u2014 "
    "your unsaved work has already moved out and changed the locks."
)

MAX_CHARS = 199


def main():
    # Validate first: a bad line must never leave an entry file behind.
    problems = []
    if not 1 <= len(LINE) <= MAX_CHARS:
        problems.append(f"line is {len(LINE)} characters (must be 1-199)")
    if "\n" in LINE or "\r" in LINE:
        problems.append("line must be exactly one line")
    if LINE != LINE.strip():
        problems.append("line must not start or end with whitespace")
    if not LINE.strip():
        problems.append("line is only whitespace")
    if problems:
        for line in problems:
            print(f"main.py: {line}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    print(f"main.py: wrote {target} ({len(LINE)} characters)")
    print(f"main.py: {LINE!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
