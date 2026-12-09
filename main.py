#!/usr/bin/env python3
"""One-line proof of humanity for make.fun's
"Funniest I'm-Not-a-Robot Proof Wins" bounty.

The program assembles a single sentence and writes it to entry.txt.
The sentence is a small confession: the writer only managed to prove
they were human by failing the robot check twice and then losing their
temper at the checkbox, as if the little square personally owed them
something. The joke lands because the proof of being human is exactly
the kind of petty, irrational outburst no well-behaved bot would make.
"""

import os
import sys


def build_line() -> str:
    """Compose the entry sentence from its parts."""
    attempt = "I proved I'm human by failing the robot test twice"
    outburst = "then yelling at the checkbox like it owed me money"
    return f"{attempt}, {outburst}."


def count_words(text: str) -> int:
    return len(text.split())


def main() -> int:
    line = build_line()
    if not line.strip():
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if len(line) > 250:
        print(f"error: entry is {len(line)} chars, over the 250 limit",
              file=sys.stderr)
        return 1
    if count_words(line) > 25:
        print(f"error: entry is {count_words(line)} words, over the 25 limit",
              file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(line)
    print(f"wrote {len(line)} characters ({count_words(line)} words) "
          f"to {target}")
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
