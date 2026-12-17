"""Write the smart-fridge group-chat line to /output/entry.txt.

One short sentence, clean family-friendly English, inside the
180-character gate: the message a smart fridge sends the family
group chat after the fourth door opening at 2 AM.
"""

import os

ENTRY = (
    "Fourth opening at 2 AM: socks on cold tile, spoon ready, "
    "and he's losing a staring contest to leftover pasta."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
