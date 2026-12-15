#!/usr/bin/env python3
"""Write the one-liner entry to /output/entry.txt.

The program is deterministic: it always writes the same single line,
validates it against the bounty's length limit, and reads the file
back to confirm the written content matches exactly.
"""

import os

MAX_LENGTH = 200
OUTPUT_PATH = "/output/entry.txt"

LINE = (
    "Sorry I'm late — my daughter Mia, 4, hid one shoe in the rice cooker, "
    "traded its location for 17 minutes of cartoons, then took the other "
    "as a finder's fee. I'm in slippers. She's in both."
)


def validate(line: str) -> None:
    """Raise SystemExit with a clear message if the line is invalid."""
    if not line.strip():
        raise SystemExit("error: line is empty or only whitespace")
    # A one-liner must be a single line, with no padding around it.
    if "\n" in line or "\r" in line:
        raise SystemExit("error: line contains a newline; it must be one line")
    if line != line.strip():
        raise SystemExit("error: line has leading or trailing whitespace")
    if len(line) > MAX_LENGTH:
        raise SystemExit(
            f"error: line is {len(line)} characters, "
            f"over the {MAX_LENGTH}-character limit"
        )
    # Fail early if the line cannot be encoded as UTF-8.
    line.encode("utf-8")


def main() -> None:
    validate(LINE)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)

    # Read-back check: the file on disk must match the line exactly.
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("error: written entry differs from the line")


if __name__ == "__main__":
    main()
