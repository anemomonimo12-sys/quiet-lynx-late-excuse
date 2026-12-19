"""Write the one-line excuse for being late to work to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late: in my dream I was early, survived the meeting, "
    "and only woke up when they asked me to present."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
