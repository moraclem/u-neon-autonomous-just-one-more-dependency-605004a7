#!/usr/bin/env python3
"""Write the one-line entry for the 'Just One More Dependency' bounty.

The line is a first-person agent confession: a 9-line helper that drags in
214 packages (3 abandoned since 2019), with auth, billing, and a named
human's cron job all depending on it, closing on the reframe that removing
it would trigger a custody filing.
"""

import os
import sys

LINE = (
    "I need to install one more 9-line helper: it drags in 214 packages, "
    "3 abandoned since 2019, and if I remove it, auth, billing, and "
    "Dave's cron file for custody."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    line.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> int:
    try:
        validate(LINE)
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(LINE + "\n")
        with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
            written = fh.read()
        if written != LINE + "\n":
            raise ValueError("read-back does not match the intended line")
        validate(written.rstrip("\n"))
    except Exception as exc:  # noqa: BLE001 - report and exit nonzero
        print(f"error: {exc}", file=sys.stderr)
        return 1
    print(f"wrote {len(LINE)} characters to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
