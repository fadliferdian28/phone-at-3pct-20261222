"""Your Phone at 3%: one line from a dying phone.

Writes a single original sentence (at most 140 characters) spoken by a
phone whose battery has just hit 3 percent, to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

LINE = (
    "I spent my last 3% brightening for one final notification, "
    "and it was your screen-time report telling you to put me down."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
