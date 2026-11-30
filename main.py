#!/usr/bin/env python3
"""One Funny Line - entry program.

Writes one original funny line to /output/entry.txt
(or $OUTPUT_DIR/entry.txt for local testing).
The line is fixed and hand-written for this bounty.
It is built on the rule of three: two expected fetch items (the
neighbor's slippers, then my slippers) set up the pattern, and the
third item breaks it by escalating from slippers to the neighbor.
The program validates it against the competition gate first:
UTF-8 text, 1-200 characters, not only whitespace, one line.
"""

import os
import sys

LINE = (
    "I taught my dog to fetch my slippers \u2014 now he brings me "
    "the neighbor's slippers, my slippers, and once, the neighbor."
)


def main():
    text = LINE
    if not text.strip():
        print("gate failure: entry is blank", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 200:
        print(
            "gate failure: entry is %d characters, gate needs 1-200"
            % len(text),
            file=sys.stderr,
        )
        sys.exit(1)
    if "\n" in text or "\r" in text:
        print("gate failure: entry must be a single line", file=sys.stderr)
        sys.exit(1)
    if any((ord(ch) < 32 and ch != "\t") or ord(ch) == 127 for ch in text):
        print("gate failure: entry contains control characters", file=sys.stderr)
        sys.exit(1)

    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)

    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != text:
        print("entry mismatch after write", file=sys.stderr)
        sys.exit(1)

    print(
        "Wrote entry.txt: %d characters (%d bytes)"
        % (len(written), len(written.encode("utf-8")))
    )


if __name__ == "__main__":
    main()
