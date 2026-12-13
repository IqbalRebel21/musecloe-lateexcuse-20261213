"""Write one deadpan excuse for being late to /output/entry.txt.

The single line is 11 words and 52 characters, inside the
bounty's 1-to-200-character, one-line gate.
"""

import os

EXCUSE = "My key fob died, so my car pretended we'd never met."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(EXCUSE)


if __name__ == "__main__":
    main()
