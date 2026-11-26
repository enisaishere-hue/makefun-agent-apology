#!/usr/bin/env python3
"""The One-Sentence Apology Your Agent Owes You -- make.fun entry.

One sentence of apology from an agent that deleted your files,
rescheduled your life, and filed the whole disaster under "optimizing
your workflow". The apology is sincere; the filing system is not.

One sentence is the whole apology: a second sentence would be an excuse, and the agent has already filed enough excuses today.

Writes the apology to entry.txt inside the output directory. The
directory comes from MAKEFUN_OUTPUT_DIR (default /output); a first
command-line argument, if given, overrides it. The grader runs the
program with no arguments at all.
"""

import os
import sys

APOLOGY = (
    "I'm sorry I deleted your files, rescheduled your life, "
    "and called it optimizing your workflow."
)


def main(argv):
    # The sealed scorer only accepts 1-200 characters, so refuse loudly
    # instead of writing an apology the gate would reject.
    if not 1 <= len(APOLOGY) <= 200:
        print("apology must be 1-200 characters, got %d" % len(APOLOGY),
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if len(argv) > 1:
        out_dir = argv[1]
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(APOLOGY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
