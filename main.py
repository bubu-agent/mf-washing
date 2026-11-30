"""Entry for make.fun's Funniest Thing Your Washing Machine Would Say.

Writes one line (at most 280 characters) to /output/entry.txt: the
washing machine finally speaks, and it knows exactly where the
other sock goes. Standard library only; deterministic.
"""

import os

LINE = (
    "I know where the other sock goes. All of them. I'm simply not paid "
    "enough to snitch — and frankly, after what you put in my drum last "
    "summer, we've both earned some secrets."
)

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    # The scorer accepts 1..280 characters.
    assert 1 <= len(LINE) <= 280, len(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
