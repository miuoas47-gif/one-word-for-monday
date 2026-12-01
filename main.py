#!/usr/bin/env python3
"""One Word for Monday — write the replacement word to /output/entry.txt.

The word is "Munday": Monday's own twin spelling, a name that reads
straight off a calendar, is easy to say out loud, and slides into any
sentence where Monday would go ("See you on Munday").
"""

import os

WORD = "Munday"  # one word, six letters, no spaces: a name, not a joke
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")


def main() -> int:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(WORD)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
