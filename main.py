#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single original line -- the honest review a cat would give its
human -- to /output/entry.txt. The line is a genuine cat's-eye verdict:
it praises the warm laptop and the lap, then turns on the human for
locking the bathroom door and blaming the cat for the 3am zoomies that
the human's own wiggling feet started.
"""

import os

ENTRY = (
    "Warm laptop, excellent lap, but he locks the bathroom door "
    "and blames me for the 3am zoomies his wiggling feet started."
)


def main() -> None:
    # The gate allows 1 to 120 characters; refuse to write an invalid entry.
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry is {len(ENTRY)} characters, gate needs 1-120")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
