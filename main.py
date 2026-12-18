#!/usr/bin/env python3
"""ExcuseMe entry writer.

Writes one App Store style description for an app that generates
funny, boss-ready excuses for being late to work, to
/output/entry.txt (falling back to ./output/entry.txt locally).
"""

import os

ENTRY = (
    "ExcuseMe turns being late into a one-tap, boss-ready excuse: "
    "pick your delay (traffic, alarm, toddler), choose funny or "
    "professional, and get a line like 'My alarm clock filed for "
    "overtime.' Copy it to Slack, text, or email in seconds, save "
    "your favorites, and walk in smiling. Download ExcuseMe free "
    "\u2014 never improvise at the door again!"
)


def write_entry() -> str:
    """Write ENTRY to /output/entry.txt, or ./output/entry.txt locally."""
    for base in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(base, exist_ok=True)
            path = os.path.join(base, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 500 characters.
    assert 1 <= len(ENTRY) <= 500, f"entry is {len(ENTRY)} chars, gate is 1-500"
    assert ENTRY.strip(), "entry must not be only white space"
    path = write_entry()
    print(f"wrote {len(ENTRY)} chars to {path}")
    print(ENTRY)


if __name__ == "__main__":
    main()
