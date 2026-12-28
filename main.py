"""Write the Monday-ate-my-alarm rebuild excuse to /output/entry.txt."""

import os

LINE = (
    "At 6:05 Monday bit my alarm in half, wore the snooze button as a tooth, "
    "and smiled through my 7:30 standup: fed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
