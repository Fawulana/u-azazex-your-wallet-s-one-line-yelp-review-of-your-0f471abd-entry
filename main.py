"""Write the wallet's one-line Yelp review to /output/entry.txt."""

import os

# 195 characters: inside the 1-199 gate, one line, no trailing newline.
LINE = (
    "★★☆☆☆ Ambience: lint. Service: he bought a $64 LED sword at "
    "2:13 a.m., pays for a meditation app unopened since March, "
    "apologizes to the card reader—never me. Two stars, both for "
    "the pocket-pats."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
