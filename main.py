"""Santa's Late Delivery Excuse — one line, Santa's voice at the door.

Revision v2: cut "apologize to the parents" (explains the gag) for the
sharper, shorter punchline "take the blame" — one specific scene, twist
in the final words, 101 characters.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry I'm late — I delivered a trumpet to a house with a new baby "
    "and had to stay and take the blame."
)


def main() -> None:
    out_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
