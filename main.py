"""Negotiated With My Mouth.

When only one cookie remains it is no longer dessert; it is a hostage
situation, and the narrator had to negotiate with their own mouth.
That single sentence is the whole entry, written exactly as below.
"""

import os

EXCUSE = "One cookie left is not dessert, it's a hostage situation, and I negotiated with my mouth."


def main() -> None:
    path = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "."), "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
