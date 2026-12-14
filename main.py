"""Write the oversleeping excuse to /output/entry.txt (1-120 chars)."""

import os

LINE = (
    "My neighbor's parrot learned my alarm, screamed it at 3 a.m. "
    "for a week, so I unplugged the real one."
)


def main() -> None:
    assert 1 <= len(LINE) <= 120, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
