"""Funniest Loading Screen Tip for Real Life Wins entry."""

import os

ENTRY = (
    "Tip: adulthood is just laundry, inbox, and rent "
    "\u2014 handle one crisis a day and call the other two still loading."
)


def validate(text):
    if not text:
        raise ValueError("entry must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text.split()) > 25:
        raise ValueError("entry must be at most 25 words")
    if "loading" not in text:
        raise ValueError('entry must contain "loading"')
    if "rent" not in text:
        raise ValueError('entry must contain "rent"')
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    if "\t" in text:
        raise ValueError("entry must not contain tab characters")
    if any(ord(char) < 32 or ord(char) == 127 for char in text):
        raise ValueError("entry must not contain control characters")
    if text[-1] not in ".!?":
        raise ValueError("entry must end with punctuation")
    return text


def main():
    text = validate(ENTRY)
    output_path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(output_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
