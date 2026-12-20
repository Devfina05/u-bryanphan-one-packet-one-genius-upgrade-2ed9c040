#!/usr/bin/env python3
"""One Packet, One Genius Upgrade entry.

Writes one sentence (at most 180 characters) naming the single best
upgrade for a packet of instant noodles to /output/entry.txt.
Outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
    cat out/entry.txt

The upgrade is the classic yolk-and-mayo emulsion: Kewpie mayo is
already an egg-yolk emulsion seasoned with rice vinegar and MSG, so
whisking in one more yolk and loosening it with hot starchy broth
gives a glossy, clinging sauce with tonkotsu-like richness, garlic
warmth and tang, using only cheap fridge staples and one extra bowl.
"""

import os
import sys
from pathlib import Path

ENTRY_PARTS = [
    "Whisk an egg yolk with Kewpie mayo, grated garlic and a ladle of ",
    "hot broth, then toss the noodles through the glossy emulsion "
    "until they taste like tonkotsu.",
]
ENTRY = "".join(ENTRY_PARTS)
MAX_CHARS = 180


def validate(text: str) -> None:
    """Enforce the gate: UTF-8 text, 1-180 chars, one sentence."""
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, outside 1-{MAX_CHARS}")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    for word in ("yolk", "Kewpie", "garlic", "broth", "tonkotsu"):
        if word not in text:
            raise ValueError(f"entry is missing {word!r}")
    text.encode("utf-8")  # raises if not encodable


def main(argv: list[str]) -> int:
    validate(ENTRY)
    if "--verify" in argv:
        # Byte-exact round-trip checks without touching /output.
        assert ENTRY.encode("utf-8").decode("utf-8") == ENTRY
        assert "".join(ENTRY_PARTS) == ENTRY
        assert ENTRY == ENTRY.strip()
        assert "\n" not in ENTRY
        print(f"verify OK: {len(ENTRY)} chars, one sentence, single line")
        return 0
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters to {out_dir / 'entry.txt'}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
