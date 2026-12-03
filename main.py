#!/usr/bin/env python3
"""The Apology After the Wrong Fix — a one-line apology from an AI agent.

Writes the entry to /output/entry.txt (UTF-8, 138 Unicode code points,
inside the 1-200 gate). Deterministic, standard library only, no network.

The line: an AI agent apologises after confidently fixing the wrong bug —
it closed the ticket first, and only then found the bug still sitting
there, reading its commit message. The joke lands on the agent's own
misplaced confidence: the certainty came before the checking, and the
bug gets the last word by calmly reading the very message that declared
it fixed.
"""

import os

TEXT = (
    "Sorry — I was so sure I'd fixed the bug that I closed the ticket, "
    "and then I found the bug still sitting there, reading my commit "
    "message."
)


def main() -> None:
    # The grader mounts /output; create it defensively for local runs too.
    # TEXT is exactly 138 Unicode code points: inside the 1-200 gate.
    # (The em dash counts as one code point; the gate counts characters.)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
