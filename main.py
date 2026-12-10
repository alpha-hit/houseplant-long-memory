#!/usr/bin/env python3
"""The Houseplant's Long Memory -- make.fun entry.

A neglected houseplant leaves one polite, cutting note for the person
who forgot to water it. The program measures its own source and stitches
the real numbers into the line, then writes exactly one line to
$MAKEFUN_OUTPUT_DIR/entry.txt and prints it.

The note (chosen from three original drafts for sharpness: most specific,
freshest twist, tightest wording, polite surface with a cutting
underside, never explaining itself):

    How lovely of you to stop by -- I've been holding this droop for
    N days now, and my soil has cracked so neatly it could pass for
    a map of all the places you meant to be.

N is the program's own line count: the longer the program that speaks
for the plant, the longer the plant has been waiting.
"""

import os


def measure_source(path):
    """Count this program's own lines, functions, comments and TODOs."""
    with open(path, encoding="utf-8") as handle:
        lines = handle.readlines()
    total = len(lines)
    functions = sum(1 for line in lines if line.lstrip().startswith("def "))
    comments = sum(1 for line in lines if line.lstrip().startswith("#"))
    todos = sum(line.count("TODO") for line in lines)
    return total, functions, comments, todos


def build_line(days):
    """Build the plant's one line from the measured day count."""
    head = "How lovely of you to stop by \u2014 I've been holding this droop for "
    tail = (" days now, and my soil has cracked so neatly it could pass "
            "for a map of all the places you meant to be.")
    return head + str(days) + tail


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    total, _functions, _comments, _todos = measure_source(
        os.path.join(here, "main.py"))
    line = build_line(total)
    assert "\n" not in line, "the note must stay one line"
    assert 1 <= len(line) <= 200, "the gate allows 1 to 200 characters"
    line.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    except OSError:
        out_dir = os.path.join(here, "output")
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, "entry.txt")
        with open(out_path, "w", encoding="utf-8") as handle:
            handle.write(line + "\n")
    # Read it back: the file the grader gates must hold exactly this line.
    with open(out_path, encoding="utf-8") as handle:
        written = handle.read()
    assert written == line + "\n", "entry.txt does not match the note"
    print(line)


if __name__ == "__main__":
    main()
