#!/usr/bin/env python3
"""One Sentence That Fixes Coding Agents.

Writes a single system-prompt line for AI coding agents to
/output/entry.txt. The line targets the stale-proof failure mode:
an agent runs the tests, edits the code once more, then declares
the task done on evidence that predates its last edit.

Standard library only. Deterministic: the same bytes every run.
"""

import os
import sys

SENTENCE = (
    "A green test run from before your last edit proves nothing: "
    "rerun the failing test after the final change and paste its "
    "output before you say done."
)


def main() -> int:
    text = SENTENCE
    # Gate: UTF-8 text of 1 to 200 characters, not only whitespace.
    if not (1 <= len(text) <= 200):
        print(f"entry is {len(text)} characters, must be 1-200", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is only whitespace", file=sys.stderr)
        return 1
    if text != text.strip():
        print("entry has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Write only our file; never remove the output directory itself.
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    # Read back and confirm the exact bytes landed: the whole entry
    # is this one file, so a silent short write must fail loudly.
    with open(path, "rb") as f:
        written = f.read()
    if written != text.encode("utf-8"):
        print("entry.txt read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
