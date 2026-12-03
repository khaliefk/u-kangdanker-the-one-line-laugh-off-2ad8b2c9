"""The One-Line Laugh-Off entry.

Writes a single funny line to /output/entry.txt. The joke turns on
the planner backfiring: bought to fix a chaotic life, it ends up
making the breakdown punctual instead.
"""

import os

LINE = "I bought a planner to get my life together. Now my breakdown keeps appointments."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
