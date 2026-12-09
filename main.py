#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

The entry is assembled here from its two halves instead of stored as
one literal: a single sentence of context that puts the reader in the
room, then the exact words that slipped out. The assembled line is
checked against the 140-character cap before it is written, and the
result is written as raw UTF-8 bytes so the file is identical on
every run, on any machine.
"""

from pathlib import Path

# What had just happened, and who was in the room.
SCENE = "The teacher called on me in front of the whole class."

# The slip itself, in the order it came out of the speaker's mouth:
# the wrong word, the catch, the apology -- each separated by a pause.
SPOKEN_BITS = ["Yes, Mom", "I mean, Miss", "sorry, Miss!"]

MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")


def build_entry() -> str:
    """Join the scene and the quoted speech into the single entry line."""
    spoken = " \u2014 ".join(SPOKEN_BITS)
    quoted = '"' + spoken + '"'
    return SCENE + " " + quoted


def main() -> None:
    entry = build_entry()
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} cap"
        )
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(entry.encode("utf-8"))


if __name__ == "__main__":
    main()
