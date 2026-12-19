"""Write the one-line excuse for being late to work to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: I dreamed I'd already done today, "
    "and my alarm didn't have the heart to make me repeat it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
