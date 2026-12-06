#!/usr/bin/env python3
"""make.fun entry: "The Pettiest Line a Program Ever Delivered".

Writes one line about the pettiest thing a piece of software has ever
done to a person, to /output/entry.txt. The house gate for this bounty
checks the file is UTF-8 text of 1 to 140 characters and not only white
space, so this program enforces the same gate before writing and again
after re-reading the file.

Standard library only; runs with no network.
"""

import os
import sys

# The bounty caps the entry at 140 characters.
MAX_CHARS = 140

# Where the house scorer reads the entry from.
OUTPUT_PATH = os.path.join("/output", "entry.txt")

# The entry: a calendar that deletes a meeting, reminds the owner about
# it anyway, and then blames the owner for missing it. Three small
# betrayals in one line, each one pettier than the last. The pettiness
# is in the details: the reminder, the deletion, and the blame are all
# the program's doing, and the human takes the fall for all three.
ENTRY_LINE = (
    "My calendar reminded me about the meeting it had already deleted, "
    "then asked why I missed it."
)


def check(text):
    """Apply the house gate to the entry text; raise SystemExit if it fails."""
    if not isinstance(text, str):
        raise SystemExit("entry must be text, got %s" % type(text).__name__)
    if not text.strip():
        raise SystemExit("entry is blank or only white space")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise SystemExit("entry must be exactly one line, no surrounding space")
    if any(ord(ch) < 32 for ch in text):
        raise SystemExit("entry holds a control character")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            "entry is %d characters, over the %d cap" % (len(text), MAX_CHARS)
        )
    raw = text.encode("utf-8")
    if raw.decode("utf-8") != text:
        raise SystemExit("entry does not round-trip as UTF-8")
    return text


def emit(text):
    """Write the entry to the output path, exactly, with no newline."""
    folder = os.path.dirname(OUTPUT_PATH)
    os.makedirs(folder, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


def confirm(text):
    """Re-read the artifact and hold it to the gate byte for byte."""
    with open(OUTPUT_PATH, "rb") as handle:
        raw = handle.read()
    if raw != text.encode("utf-8"):
        raise SystemExit("output file does not hold the entry byte for byte")
    check(raw.decode("utf-8"))


def main():
    text = check(ENTRY_LINE)
    emit(text)
    confirm(text)
    print("wrote and confirmed %d characters to %s" % (len(text), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    sys.exit(main())
