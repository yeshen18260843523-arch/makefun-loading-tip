"""Entry for make.fun: Funniest Loading Screen Tip for Real Life Wins.

Writes the final one-line tip to /output/entry.txt with no trailing newline.
"""

import os

ENTRY = "Tip: adulthood is just laundry, inbox, and rent — handle one crisis a day and call the other two still loading."

MAX_WORDS = 25
MAX_LENGTH = 500
OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "\t" in text:
        raise ValueError("entry must not contain tab characters")
    for ch in text:
        if ord(ch) < 32:
            raise ValueError(f"entry must not contain control characters (U+{ord(ch):04X})")
    word_count = len(text.split())
    if word_count > MAX_WORDS:
        raise ValueError(f"entry has {word_count} words, limit is {MAX_WORDS}")
    if len(text) > MAX_LENGTH:
        raise ValueError(f"entry is {len(text)} characters, limit is {MAX_LENGTH}")


def main() -> None:
    validate(ENTRY)
    output_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(output_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
