"""The Houseplant's Long Memory.

Writes the note a neglected houseplant leaves for the person who
forgot to water it: one line, polite on the surface, cutting underneath.
"""

import os

# The note: courtesy first ("No rush"), one concrete piece of plant
# life (soil dry since Tuesday), and the sting lands on the last word —
# "character" — so the guilt arrives after the politeness, not before it.
LINE = "No rush \u2014 my soil has been dry since Tuesday. I hear thirst builds character."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
