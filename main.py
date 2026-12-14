"""Reverse-Engineering My Own Nod.

Entry for make.fun's "The Honest Excuse": a small program that writes
one line -- the excuse you give your boss for missing a deadline,
honest enough that it might actually work -- to /output/entry.txt.
"""

import os

# The confession is the joke: the nodding was instant, the understanding
# took three days, and asking one question on Monday would have been
# cheaper than both. Specific days keep it small enough to be true.
LINE = (
    "Sorry it's late: I nodded through Monday's 20-minute brief like I "
    "understood it, then spent three days quietly finding out what I'd "
    "agreed to."
)


def main() -> None:
    assert 1 <= len(LINE) <= 280, "entry must be 1-280 characters"
    out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
