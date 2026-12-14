"""Write the one-line alarm-clock excuse entry to entry.txt.

Writes exactly ENTRY (no trailing newline) to /output/entry.txt when
that directory is writable, otherwise to ./entry.txt, and prints it.
"""

import sys
from pathlib import Path

ENTRY = (
    "You smashed my snooze button nine damn times yesterday, so this morning "
    "I snoozed you back — straight past 7 a.m., work, and into unemployment."
)


def main() -> None:
    # Guard the brief's hard limits so a future edit cannot silently
    # write an invalid (empty, over-long, or multi-line) entry.
    if not 1 <= len(ENTRY) <= 200 or "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError(
            f"ENTRY must be a single line of 1-200 characters, got {len(ENTRY)}"
        )
    destination = Path("/output/entry.txt")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path("entry.txt")
        fallback.write_text(ENTRY, encoding="utf-8")
        print(
            f"Note: could not write {destination}, wrote {fallback} instead.",
            file=sys.stderr,
        )
    print(ENTRY)


if __name__ == "__main__":
    main()
