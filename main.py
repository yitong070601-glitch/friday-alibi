"""The Friday Afternoon Alibi.

The entry program for make.fun's "The Friday Afternoon Alibi" bounty
(u-ronigrv-the-friday-afternoon-alibi-aa9a426d).

It writes one line -- the alibi for leaving early on a Friday afternoon
-- to /output/entry.txt. The line is fixed text: the program is
deterministic, takes no input, reads nothing from the network, and
writes exactly one line of 141 characters.
"""

import os

LINE = (
    "I left at 3 p.m. Friday because my laptop filed a formal "
    "complaint: awake since Monday, it demanded the weekend off too "
    "\u2014 and HR approved it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the gate counts every character, so the file
    # holds exactly the one line, 141 characters, nothing else.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
