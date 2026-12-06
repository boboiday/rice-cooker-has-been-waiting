#!/usr/bin/env python3
"""One line in the voice of a rice cooker that has watched its person
from the kitchen counter for years."""

import os

# Six years of midnight visits, and the bowl drawer might as well not exist.
ENTRY = "I have watched you eat cold rice from my pot at 2 a.m. for six years, standing in the dark, and you still have not learned to use a bowl."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        # End the file with the same newline print() adds, so what lands
        # on screen and what lands in the file are byte-for-byte alike.
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
