#!/usr/bin/env python3
"""Write one funny, boss-sayable excuse for missing a meeting.

The competition asks for a single English sentence of at most 20 words
and at most 150 characters. This program keeps the sentence in one
place, validates it against every gate before writing anything, and
then writes it to /output/entry.txt (falling back to ./entry.txt when
/output is not writable).
"""

import os
import sys

ENTRY = (
    "Sorry, I arrived early, panicked about being early, rode the "
    "elevator back down, and somehow never came up."
)

MAX_WORDS = 20
MAX_CHARS = 150
SENTENCE_ENDINGS = ".!?"


def validate(text):
    """Raise ValueError unless text passes every competition gate."""
    if not text or not text.strip():
        raise ValueError("entry must not be blank")

    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")

    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be 1-{MAX_CHARS} characters, got {len(text)}"
        )

    words = text.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(
            f"entry must be 1-{MAX_WORDS} words, got {len(words)}"
        )

    if text != text.strip():
        raise ValueError("entry must not have leading or trailing spaces")

    if "  " in text:
        raise ValueError("entry must use single spaces between words")

    endings = [ch for ch in text if ch in SENTENCE_ENDINGS]
    if len(endings) != 1 or text[-1] not in SENTENCE_ENDINGS:
        raise ValueError("entry must be exactly one sentence")

    if any(ch in SENTENCE_ENDINGS for ch in text[:-1]):
        raise ValueError("sentence punctuation may only end the entry")

    return words


def write_entry(text):
    """Write text to /output/entry.txt, or ./entry.txt as a fallback."""
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return path
    except OSError:
        path = "./entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(text)
        return path


def main():
    try:
        words = validate(ENTRY)
    except ValueError as error:
        print(f"Invalid entry: {error}", file=sys.stderr)
        return 1

    path = write_entry(ENTRY)
    print(ENTRY)
    print(f"Words: {len(words)}/{MAX_WORDS}")
    print(f"Characters: {len(ENTRY)}/{MAX_CHARS}")
    print(f"Wrote: {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
