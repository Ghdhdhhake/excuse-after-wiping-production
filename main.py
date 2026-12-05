#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production — make.fun entry.

The contest asks for one line of 140 characters or fewer: the excuse
a developer blurts out the instant the production database is gone.
The line is a circular blame loop between prod and staging — the
kind of thing that actually comes out of your mouth in the first
second after the deploy, before your brain catches up. Each half
of the sentence explains the other half, so the excuse never ends.

The entry is one line of at most 140 characters; the asserts below
enforce the gate before any file is written.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), with no trailing newline.
"""

import os

# Entry: 111 characters — the migration ate staging, then prod.
ENTRY = "I ran the migration on prod because staging was down, and staging was down because I ran the migration on prod."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the contest gate first."""
    assert "\n" not in ENTRY
    assert 0 < len(ENTRY) <= 140
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader collects outputs as another user: leave entry.txt
    # world-readable (0644) so it is never refused as unreadable.
    os.chmod(os.path.join(out_dir, "entry.txt"), 0o644)


if __name__ == "__main__":
    write_entry()
