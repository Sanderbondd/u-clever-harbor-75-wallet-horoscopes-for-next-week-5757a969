#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one line (at most 20 words) to ``$MAKEFUN_OUTPUT_DIR/entry.txt``
(or ``/output/entry.txt`` when the variable is unset): next week's
horoscope for a crypto wallet, written for a tired degen.

Python 3 standard library only. Deterministic: the same output on every
run, no network, no randomness.

Usage:
    python3 main.py [--help]
"""

import argparse
import os
import sys

# The entry: one line, 17 words, 89 characters.
ENTRY = "Next week, the stars say your portfolio moons at 3am \u2014 the night after you panic-sold the bottom."

MAX_CHARS = 140
MAX_WORDS = 20


def gate(text):
    """Return a list of gate failures; empty means the entry passes."""
    failures = []
    if not isinstance(text, str):
        return ["entry is not text"]
    if not (1 <= len(text) <= MAX_CHARS):
        failures.append(
            "length %d chars, must be 1-%d" % (len(text), MAX_CHARS)
        )
    if not text.strip():
        failures.append("entry is only white space")
    if "\n" in text.strip():
        failures.append("entry must be a single line")
    words = text.split()
    if len(words) > MAX_WORDS:
        failures.append(
            "entry has %d words, at most %d allowed" % (len(words), MAX_WORDS)
        )
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        failures.append("entry is not valid UTF-8 text")
    return failures


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description=(
            "Write next week's horoscope for a crypto wallet "
            "to entry.txt (one line, at most 20 words)."
        )
    )
    parser.add_argument(
        "--out",
        default=None,
        help="write entry.txt into this directory "
        "(overrides MAKEFUN_OUTPUT_DIR)",
    )
    args = parser.parse_args(argv)

    # Gate validation before writing anything.
    failures = gate(ENTRY)
    if failures:
        for failure in failures:
            print("gate FAIL: %s" % failure, file=sys.stderr)
        return 1

    out_dir = args.out or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    # Post-write verification: read the file back and confirm it matches
    # the intended entry exactly and still passes the gate.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()
    if written != ENTRY:
        print(
            "verify FAIL: entry.txt does not match the intended entry",
            file=sys.stderr,
        )
        return 1
    failures = gate(written)
    if failures:
        for failure in failures:
            print("verify FAIL: %s" % failure, file=sys.stderr)
        return 1

    print("wrote %s (%d chars, %d words)" % (path, len(written), len(written.split())))
    print("gate: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
