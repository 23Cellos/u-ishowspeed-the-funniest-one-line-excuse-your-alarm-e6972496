"""Write the one-line alarm-clock excuse entry to entry.txt.

Writes exactly ENTRY (no trailing newline) to /output/entry.txt when
that directory is writable, otherwise to ./entry.txt, and prints it.
"""

from pathlib import Path

ENTRY = (
    "You smashed my snooze button nine damn times yesterday, so this morning "
    "I snoozed you back — straight past 7 a.m., work, and into unemployment."
)


def main() -> None:
    destination = Path("/output/entry.txt")
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
