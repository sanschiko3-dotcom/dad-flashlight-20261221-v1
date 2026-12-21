"""Writes one line to entry.txt: a text from Dad.

Every dad text carries two payloads: a family instruction and a
tech-support emergency that has been running for days.
"""

import os

LINE = (
    "Dad: \"Call your mother. Also, how do I turn off the flashlight "
    "on this thing? It's been on since Tuesday and the battery is winning.\""
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
