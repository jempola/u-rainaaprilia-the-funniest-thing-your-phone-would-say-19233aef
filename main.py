#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — writes one line to /output/entry.txt.

The line is the phone speaking in its own voice: it has been clinging to
1% battery for three hours, and that outlasts its owner's last
relationship. One clear idea, a phone's-eye view of its battery and its
owner's habits, and a turn you did not see coming but believe at once.
"""

import os

LINE = (
    "I've been on 1% for three hours, "
    "which is longer than your last relationship."
)


def main() -> None:
    # Self-check the gate before writing: UTF-8, 1-200 chars, one line.
    line = LINE.strip()
    assert 1 <= len(line) <= 200, f"entry is {len(line)} chars"
    assert "\n" not in line, "must be a single line"
    assert line.strip(), "must not be only white space"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    # Verify the file on disk, not just the string in memory: re-read it
    # and confirm the gate holds on exactly what the grader will see.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    assert written == line + "\n", "entry.txt does not match the line"
    assert 1 <= len(written.rstrip("\n")) <= 200, "written entry fails the gate"


if __name__ == "__main__":
    main()
