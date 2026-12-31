"""Three Stamped Days entry.

Writes the latest the_build text returned by the external run, word for
word, to $MAKEFUN_OUTPUT_DIR/entry.txt (capped at 1000 characters).
The three days are stamped RAISIN, NEEDLE and EMBER; the_build.txt
holds the final verified text (exactly 1000 characters, product on
sale). record.txt remains only as a fallback so the entry is never
blank.
"""

import os
from pathlib import Path


def load_record() -> str:
    here = Path(__file__).resolve().parent
    for name in ("the_build.txt", "record.txt"):
        candidate = here / name
        if candidate.exists():
            text = candidate.read_text(encoding="utf-8").strip()
            if text:
                return text[:1000]
    return "Three stamped days: prepared, Day 1 pending; nothing invented."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(load_record(), encoding="utf-8")


if __name__ == "__main__":
    main()
