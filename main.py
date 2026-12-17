"""Negotiated With My Mouth.

When only one cookie remains it is no longer dessert; it is a hostage
situation, and the narrator had to negotiate with their own mouth.
That single sentence is the whole entry, written exactly as below.
"""

import os
from pathlib import Path

EXCUSE = "One cookie left is not dessert, it's a hostage situation, and I negotiated with my mouth."


def entry_path() -> Path:
    """Resolve entry.txt inside the output directory (cwd by default)."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".") / "entry.txt"


def main() -> None:
    path = entry_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
