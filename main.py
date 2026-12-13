"""Fridge-light one-liner entry.

Writes one line (160 characters or fewer) to /output/entry.txt,
falling back to ./entry.txt when /output is not writable locally.
"""

import os

LINE = (
    "At 3 a.m. I watched him eat the 'Happy' off the birthday cake, "
    "mumbling 'just fixing the spelling'; at breakfast he'll blame "
    "the toddler, who can't spell Happy."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
