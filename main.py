"""First Day Advice for a Brand-New AI Agent: one line, at most 140 characters.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt)
and prints the same line to stdout. The line is 105 characters, inside the
competition's 1-140 character gate, and a single sentence.
"""

import os

LINE = "Read the whole ticket before you touch the code \u2014 the real bug is usually hiding in the second paragraph."

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
