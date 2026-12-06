"""Last Slice, One Line: write one line as the slice nobody took."""

import os

LINE = (
    "Four friends chorused 'you have it,' then closed the lid on me "
    "like a group project nobody volunteered to present."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
