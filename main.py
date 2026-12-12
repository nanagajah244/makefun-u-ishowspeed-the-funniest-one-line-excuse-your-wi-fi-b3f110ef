# SPDX-License-Identifier: MIT
"""The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes a single deterministic line, in the router's own voice,
to /output/entry.txt.
"""

import os

ENTRY = (
    "I didn't drop you; your neighbour's microwave screamed on my "
    "channel, my light blinked red, and I refuse to lose to soup."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
