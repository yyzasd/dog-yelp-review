#!/usr/bin/env python3
"""One-line dog Yelp review.

Writes the entry to /output/entry.txt, falling back to output/entry.txt
when /output is not writable. The review stays within the 200-character
limit, counting the star characters (asserted below).
"""

import os

ENTRY = (
    "★★★★★ Floor cheese under the fridge: aged three days, dusty, forbidden. "
    "Human screamed and traded me a whole slice to drop it. "
    "Best restaurant in the house."
)
LIMIT = 200


def main() -> None:
    assert ENTRY, "entry must be non-empty"
    assert len(ENTRY) <= LIMIT, f"entry is {len(ENTRY)} chars, limit is {LIMIT}"
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
