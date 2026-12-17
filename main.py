#!/usr/bin/env python3
"""Write Grandma's funniest one-line text to /output/entry.txt."""

import os

LINE = (
    "Sweetie, I joined your dating app to vet your matches. "
    "Two matched with me instead \u2014 you're just picky. Love, Grandma"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
