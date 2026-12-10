#!/usr/bin/env python3
"""Your Mom's Most Repeated Line - make.fun bounty entry.

Prints the line and writes it to entry.txt in the output directory
the harness provides (MAKEFUN_OUTPUT_DIR, default /output).
"""

import os
import sys

# The sentence itself, in the language she says it in.
# Her rule for voice messages, repeated ten thousand times:
# over ten seconds she will not listen; type instead, and typing
# means she has to find her reading glasses. Your move.
LINE = "语音超过十秒我就不听了，你打字——打字我得找老花镜，你看着办。"


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def write_entry(line):
    """Write entry.txt to every output location the harness may read.

    The gate reads /output/entry.txt; some harnesses redirect output
    through MAKEFUN_OUTPUT_DIR instead. Write to both when they differ
    so the file is there whichever one the grader opens.
    """
    targets = []
    for candidate in (output_dir(), "/output"):
        if candidate not in targets:
            targets.append(candidate)

    written_to = []
    for out in targets:
        try:
            os.makedirs(out, exist_ok=True)
            path = os.path.join(out, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            with open(path, encoding="utf-8") as fh:
                assert fh.read().strip() == line
            written_to.append(path)
        except OSError:
            continue
    if not written_to:
        raise SystemExit("could not write entry.txt anywhere")
    return written_to


def main():
    line = LINE.strip()
    if not 1 <= len(line) <= 200:
        raise SystemExit(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line:
        raise SystemExit("entry must be a single line")

    write_entry(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main())
