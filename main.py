"""Where the GPS Finally Gives Up — make.fun one-liner entry.

Writes the single line a navigation device says out loud at the
moment it finally gives up on you, to /output/entry.txt.

The gate requires /output/entry.txt to be UTF-8 text of 1 to 200
characters, not only white space, so the entry is validated here
before it is written: it must be non-blank, a single line, and
within the 200-character limit.
"""

import os
from pathlib import Path

ENTRY = "Fine, I'm done. You're on your own now \u2014 and honestly, even I don't know how you got us here."

MAX_CHARS = 200


def validate_entry(entry: str) -> str:
    """Return the entry unchanged, or raise if it would fail the gate."""
    if not entry.strip():
        raise ValueError("entry must not be blank or only white space")
    if "\n" in entry.strip() or "\r" in entry:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )
    return entry


def main() -> None:
    entry = validate_entry(ENTRY)
    output_path = Path("/output/entry.txt")
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(entry + "\n", encoding="utf-8")
    except OSError:
        fallback = Path(__file__).resolve().parent / "output" / "entry.txt"
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(entry + "\n", encoding="utf-8")
        output_path = fallback
    print(entry)


if __name__ == "__main__":
    main()
