"""Late Again: The One-Line Excuse Contest entry."""

import os

LINE = (
    "Sorry I'm late \u2014 the elevator stopped at every floor "
    "like it was running for mayor and needed every single vote."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
