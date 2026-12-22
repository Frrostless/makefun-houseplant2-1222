"""Houseplant entry: a performance review from the plant.

Running this module writes the review in ``TEXT`` to a file named
``entry.txt``.  The destination folder comes from the environment
variable ``MAKEFUN_OUTPUT_DIR``; when nobody sets it, the review
lands in ``/output`` instead, which is the runner's default.

Each revision of the entry swaps only the ``TEXT`` constant.  The
small amount of machinery around it -- a length check, a folder
lookup, and the write itself -- stays the same from version to
version so the diffs stay focused on the words.
"""

import os
import sys
from pathlib import Path


# This version's review, exactly as it should appear in entry.txt.
TEXT = 'Meets expectations: you watered me 4 times in 90 days, then apologized to my one surviving leaf like it was the whole team. Rating: 2/5 — promotion to the sunny sill denied.'


# A review this short is a sentence or two, so the bounds are wide:
# they only exist to catch an emptied or runaway constant.
MIN_LENGTH = 40
MAX_LENGTH = 1000


def validate(text):
    """Return *text* unchanged, or raise ValueError if it is off."""
    if not isinstance(text, str):
        raise ValueError("the review must be a string")
    if text != text.strip():
        raise ValueError("the review has stray outer whitespace")
    if len(text) < MIN_LENGTH:
        raise ValueError("the review is too short to be complete")
    if len(text) > MAX_LENGTH:
        raise ValueError("the review is longer than this field allows")
    return text


def destination():
    """Work out which folder ``entry.txt`` belongs in."""
    from_env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    return Path(from_env) if from_env else Path("/output")


def save(text, folder):
    """Create *folder* if needed and write the review into it."""
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    path.write_text(text, encoding="utf-8")
    return path


def main():
    """Check the review, save it, and print it for the log."""
    try:
        review = validate(TEXT)
    except ValueError as problem:
        print(f"cannot submit: {problem}", file=sys.stderr)
        return 1
    save(review, destination())
    print(review)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
