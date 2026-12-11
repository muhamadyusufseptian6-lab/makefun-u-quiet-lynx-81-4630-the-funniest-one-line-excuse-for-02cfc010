"""The Funniest One-Line Excuse for Being Late (make.fun).

Writes exactly one line of text (no trailing newline) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13, standard library only.
"""

import os

ENTRY = "I stopped for one coffee, the barista wrote 'see you tomorrow' on the cup, and I took it as a scheduling instruction."


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
