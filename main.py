"""Entry program for the make.fun bounty "One Word for Monday".

Writes one word for Monday to /output/entry.txt: a single word of UTF-8
text, 1 to 20 characters, and nothing else.
"""

import os

WORD = "Mondaze"

# The gate wants one word, 1 to 20 characters; refuse a bad entry outright.
assert WORD.isalpha() and 1 <= len(WORD) <= 20


def write_entry() -> str:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(WORD)
    return path


if __name__ == "__main__":
    write_entry()
