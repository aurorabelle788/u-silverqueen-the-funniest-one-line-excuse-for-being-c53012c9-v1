"""Funniest one-line excuse for being late.

Writes one short excuse to /output/entry.txt. A fixed text constant,
validated and written deterministically. Stdlib only, no network.
"""

import os
import sys

EXCUSE = (
    "Sorry, running 10 late \u2014 my toddler hid my keys in her toy oven "
    "and charged me two imaginary biscuits for their release."
)

MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def build_entry():
    """Return the excuse as a single line with one trailing newline."""
    return EXCUSE.strip() + "\n"


def validate(text):
    """Check the gate: UTF-8 text, 1-140 characters, one line."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if len(text) < MIN_CHARS or len(text) > MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d chars, got %d" % (MIN_CHARS, MAX_CHARS, len(text))
        )
    text.encode("utf-8")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text.count("\n") != 1 or not text.endswith("\n"):
        raise ValueError("entry must be a single line ending in one newline")
    if "\r" in text:
        raise ValueError("entry must use LF line endings only")
    return True


def write_entry(path=OUTPUT_PATH):
    """Validate the excuse and write it to path, creating dirs as needed."""
    text = build_entry()
    validate(text)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)
    return path


def main(argv=None):
    """Entry point: write the excuse, or report its size with --check."""
    argv = list(sys.argv[1:] if argv is None else argv)
    if len(argv) > 1:
        raise ValueError("at most one argument (output path) is accepted")
    if argv and argv[0] in ("--check", "--report"):
        text = build_entry()
        validate(text)
        print("excuse: %d chars, %d bytes" % (len(text), len(text.encode("utf-8"))))
        print(text, end="")
        return 0
    path = argv[0] if argv else OUTPUT_PATH
    written = write_entry(path)
    print("wrote %s (%d bytes)" % (written, os.path.getsize(written)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
