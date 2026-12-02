#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

A deterministic program that writes a single one-line excuse,
spoken by an alarm clock, to <output dir>/entry.txt.

The clock defends itself: it blared on time, but the owner's dream
stole the sound and turned it into part of the dream, leaving the
clock offended while the dream took the bow — and all the credit —
for the clock's own ringing.
"""

import os
import sys

# The entry: one line, first person, clock speaking. Written fresh
# from the prose brief: claim the job was done with a livelier verb,
# the dream stole the sound and turned it into a doorbell, and the
# clock's offence closes the line as an active accusation — the dream
# took its bow, so the laugh peaks on the last words.
ENTRY = "I blared on time, but your dream stole my sound, turned it into a doorbell, and took my bow."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.path.join(os.getcwd(), "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
