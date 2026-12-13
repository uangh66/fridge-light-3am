#!/usr/bin/env python3
"""Print the fridge light's 3 a.m. line and write it to /output/entry.txt."""

from pathlib import Path

LINE = (
    "I lit your 3 a.m. raid on Mom's last pork dumpling—'quality control,' "
    "you whispered, sure she'd blame Dad at breakfast—then you ate Dad's too."
)


def validate(line: str) -> None:
    """Fail loudly if the entry ever stops being one line of <=160 chars."""
    if not line.strip():
        raise ValueError("entry must not be empty")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > 160:
        raise ValueError(f"entry is {len(line)} characters; limit is 160")


def main() -> None:
    validate(LINE)
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
