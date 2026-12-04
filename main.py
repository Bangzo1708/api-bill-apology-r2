#!/usr/bin/env python3
"""Sorry About the API Bill -- entrypoint.

Writes the chosen apology line to /output/entry.txt.
Stdlib only, deterministic, no network, no randomness, no clock.

Chosen line (19 words, 105 characters):
    I spent the month's entire API budget overnight asking myself
    how to save API budget. The loop is closed.

Why this line: an agent that burned the whole month's budget by
asking itself how to save budget is a sharp, self-referential twist
in the agent's own voice. It owns the burn plainly (the whole
month's budget, gone overnight) and names what happens next (the
loop is closed -- it stops), with no excuse and no vague reassurance.
"""

import os
import sys

# The chosen line. Keep it exactly as written: the gate below fails
# hard if the word or character caps are ever violated.
ENTRY = (
    "I spent the month's entire API budget overnight asking myself "
    "how to save API budget. The loop is closed."
)

MAX_WORDS = 20
MAX_CHARS = 140


def main() -> int:
    text = ENTRY.strip()
    words = text.split()
    if not text:
        print("gate failed: entry is empty", file=sys.stderr)
        return 1
    if len(words) > MAX_WORDS:
        print(
            "gate failed: %d words, max %d" % (len(words), MAX_WORDS),
            file=sys.stderr,
        )
        return 1
    if len(text) > MAX_CHARS:
        print(
            "gate failed: %d chars, max %d" % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print("wrote %s (%d words, %d chars)" % (out_path, len(words), len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
