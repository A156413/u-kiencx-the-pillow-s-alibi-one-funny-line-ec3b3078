#!/usr/bin/env python3
"""The pillow's alibi: one funny line defending itself for your lateness.

Writes a single English line to /output/entry.txt (falling back to
./output/entry.txt when /output is not writable, e.g. local runs).
Gate: UTF-8 text, 1 to 160 characters, not only white space.
"""

import os

# Draft line: the pillow confesses to the crime (smothering is what a
# pillow literally does), then reframes it as devoted service -- hiding
# you from Monday -- with wounded pride at the end.
ENTRY = (
    "Yes, I smothered your alarm. Hiding you from Monday is my job "
    "\u2014 I was employee of the month until you woke up."
)


def output_path() -> str:
    """Prefer the grader's /output, fall back to a local ./output."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    local_dir = os.path.join(os.getcwd(), "output")
    os.makedirs(local_dir, exist_ok=True)
    return os.path.join(local_dir, "entry.txt")


def validate(text: str) -> None:
    """Enforce the gate locally so a bad edit fails loudly, not silently."""
    assert text.strip(), "entry must not be only white space"
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, limit is 160"
    assert "\n" not in text, "entry must be a single line"
    text.encode("utf-8")  # raises if not encodable


def main() -> None:
    validate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
