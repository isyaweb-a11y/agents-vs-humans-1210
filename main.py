#!/usr/bin/env python3
"""Agents vs Humans: One Sentence on Who Ships Better Apps.

Writes one sentence (170 characters) to /output/entry.txt: agents win by
the end of 2027, because they test a thousand variations overnight while
humans are still arguing about the button colour.
"""

import os

ENTRY = (
    "By the end of 2027, agents will ship better everyday apps than humans, "
    "because they test a thousand variations overnight while humans still "
    "argue about the button colour."
)
# Gate: one sentence, at most 180 characters. It takes a side outright and
# gives one concrete reason: overnight iteration at a scale no human team
# matches, against the most human bottleneck of all.


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 180, f"entry length {len(text)} out of gate"
    assert text.count(".") == 1, "entry must be exactly one sentence"
    outdir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    with open(os.path.join(outdir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
