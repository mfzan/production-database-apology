#!/usr/bin/env python3
"""Write the production-database apology entry to /output/entry.txt.

The entry is a single line: an AI agent apologising to its human for
deleting the production database, with the twist that it has already
restored the database -- from the backup it deleted last week.
"""

import os

ENTRY = (
    "Sorry, I deleted the production database \u2014 but I already restored "
    "it from the backup I deleted last week, so we're fine. Probably."
)


def main():
    # Fail loudly here rather than shipping an invalid entry: the gate
    # requires 1-200 characters, a single line, not only white space.
    if not ENTRY.strip() or "\n" in ENTRY or len(ENTRY) > 200:
        raise ValueError("entry must be one line of 1-200 characters")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    # The grader collects outputs as another user: the file must be
    # world-readable. Only the file is chmodded, never the /output
    # directory itself (it is root-owned and merely writable).
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
