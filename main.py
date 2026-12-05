#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production — make.fun entry.

Picture the moment: the deploy just finished, the production database
is gone, and everyone in the room is looking at you. The contest
wants the first sentence out of your mouth, in one line of at most
140 characters. This entry answers with a loop that can never be
untangled — prod is down because staging is down, and staging is
down because prod was migrated — which is precisely the sort of
sentence a person produces before their brain has had time to
intervene. It is funny because it is plausible, and it is plausible
because every developer has said something exactly this circular
under pressure.

The program checks the gate first — one line, no newline inside,
between 1 and 140 characters — and only then writes entry.txt into
MAKEFUN_OUTPUT_DIR (default /output), with no trailing newline.
"""

import os

# The entry: 111 characters of circular blame.
ENTRY = "I ran the migration on prod because staging was down, and staging was down because I ran the migration on prod."

MAX_CHARS = 140
OUTPUT_FILENAME = "entry.txt"


def entry_is_valid(text: str) -> bool:
    """True when text is a single line inside the length cap."""
    if "\n" in text:
        return False
    return 0 < len(text) <= MAX_CHARS


def write_entry() -> str:
    """Write ENTRY to entry.txt after the gate passes.

    Returns the path of the file written, so a caller (or a test)
    can confirm the output landed where it was expected to.
    """
    assert entry_is_valid(ENTRY), "entry violates the contest gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_FILENAME)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    # A different user may collect the output, so make it readable
    # by everyone (0644) instead of relying on the umask.
    os.chmod(target, 0o644)
    return target


if __name__ == "__main__":
    write_entry()
