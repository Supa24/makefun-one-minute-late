"""The Funniest One-Line Excuse for Being Late: one minute, shoes on."""

LINE = (
    "Sorry I'm late — I got ready, sat down 'for one minute' with "
    "my shoes on, and woke up an hour older."
)


def main() -> None:
    import os

    assert 1 <= len(LINE) <= 140, "gate: 1 to 140 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
