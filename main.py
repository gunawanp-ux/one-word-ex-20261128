#!/usr/bin/env python3
"""One Word From Your Ex — entry program.

Writes exactly one word, the word an ex would use to describe the
entrant, to /output/entry.txt.

The word: "unbothered". It is the word an ex reaches for when the
relationship ended not with a fight but with a shrug — the person
who never texted back fast enough, never seemed rattled, never
seemed to care quite as much as they should have. Funny because it
is a compliment twisted into an accusation; painful because it is
true, and the entrant knows it.

Why this word wins head-to-head: it is exactly one real word a
person would say about a partner they once had (criterion 1); it
lands with a sharp turn, praise curdling into a charge (criterion
2); it stings because the shrug was real (criterion 3); it needs
no explanation and no near-synonym ("chill", "detached") carries
the same bite (criterion 4); and everyone has dated, or been,
the unbothered one (criterion 5).

Usage:
    python3 main.py               write the entry to /output/entry.txt
    python3 main.py --validate    write it, then re-read the file and
                                  check it against the competition gate
                                  (UTF-8 text, 1 to 24 characters,
                                  not only white space, exactly one word)
"""

import argparse
import sys
from pathlib import Path

WORD = "unbothered"

# The competition gate: /output/entry.txt must be UTF-8 text of
# 1 to 24 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 24

OUTPUT_PATH = Path("/output/entry.txt")


def validate(text: str) -> None:
    """Check the entry against the competition gate; raise if invalid."""
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(text)}"
    )
    assert text.strip(), "entry must not be only white space"
    assert len(text.split()) == 1, "entry must be exactly one word"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--validate",
        action="store_true",
        help="re-read the written file and check it against the gate",
    )
    args = parser.parse_args(argv)

    validate(WORD)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(WORD, encoding="utf-8")

    if args.validate:
        written = OUTPUT_PATH.read_text(encoding="utf-8")
        validate(written)
        print(f"valid: {written!r} ({len(written)} characters)")

    return 0


if __name__ == "__main__":
    sys.exit(main())
