"""Write one technically-true excuse for being late to /output/entry.txt."""

import os

ENTRY = (
    "Sorry I'm late. I kept getting held up by a man checking his pockets "
    "at every door. It was me."
)

assert 1 <= len(ENTRY) <= 180 and "\n" not in ENTRY


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
