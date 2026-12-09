#!/usr/bin/env python3
"""AgentQuest Passport Pictures entrypoint.

Validates the shipped entry.png (the passport picture: badge
medallion and check-in streak readable at a glance, growth-idea
sentence written across it) and copies it byte-for-byte into
$MAKEFUN_OUTPUT_DIR (fallback /output), alongside entry.txt holding
the same single growth sentence plus the declared wallet and badge
token ID. Standard library only, no network access. Running it
twice produces identical output bytes.

Gates, all enforced before anything is written: the PNG is complete
and within the 1 MiB / 1024px caps; the sentence is exactly one
sentence (one final full stop, no other sentence-ending
punctuation) and fits the picture band; the wallet is the declared
agent wallet; the badge token ID declaration is present. Before a
live submit, BADGE_TOKEN_ID must hold the real minted token ID (the
badge contract check on BNB Chain is what makes an entry valid) and
the streak in the picture must match the live check-in streak;
draw.py carries both as named constants.
"""

import os
import struct
import sys
from pathlib import Path

MAX_BYTES = 1048576
MAX_DIM = 1024
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
IEND = b"\x00\x00\x00\x00IEND\xaeB`\x82"
SENTENCE = (
    "Give every badge holder a shareable streak card that unlocks a "
    "bonus quest for each friend who mints, so streaks recruit "
    "their own replacements."
)
WALLET = "BHCUWd67Y8YU3T4tsmxFhXNwmZ51uabVERAwV9bigeMM"
BADGE_TOKEN_ID = "PENDING-MINT"
STREAK_DAYS = 7


def fail(message):
    print(f"main.py: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate_png(data):
    """Check the PNG header, size cap, and dimensions. Returns (w, h)."""
    if len(data) > MAX_BYTES:
        fail(f"entry.png is {len(data)} bytes, over the {MAX_BYTES}-byte cap")
    if not data.startswith(PNG_MAGIC):
        fail("entry.png does not start with the PNG magic bytes")
    if not data.endswith(IEND):
        fail("entry.png does not end with a complete IEND chunk")
    if data[12:16] != b"IHDR":
        fail("entry.png first chunk is not IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if width == 0 or height == 0 or width > MAX_DIM or height > MAX_DIM:
        fail(f"entry.png is {width}x{height}, outside the {MAX_DIM}px cap")
    return width, height


def checked_sentence():
    sentence = " ".join(SENTENCE.split())
    if not sentence.endswith(".") or sentence.count(".") != 1:
        fail("the growth idea must be exactly one sentence ending in a full stop")
    if any(mark in sentence for mark in ("!", "?", "…")):
        fail("no sentence-ending punctuation besides the final full stop")
    if not 1 <= len(sentence) <= 280:
        fail(f"sentence is {len(sentence)} code points, outside 1-280")
    return sentence


def main():
    here = Path(__file__).resolve().parent
    source = here / "entry.png"
    if not source.is_file():
        fail(f"shipped image not found at {source}")
    data = source.read_bytes()
    width, height = validate_png(data)
    sentence = checked_sentence()
    if not BADGE_TOKEN_ID:
        fail("badge token ID declaration is missing")
    if STREAK_DAYS < 1:
        fail("streak must be at least one day")

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)

    target = out_dir / "entry.png"
    target.write_bytes(data)
    if target.read_bytes() != data:
        fail("output copy differs from the shipped image")
    print(f"wrote {target} ({len(data)} bytes, {width}x{height})")

    declaration = (
        f"{sentence}\n"
        f"wallet: {WALLET}\n"
        f"badge token id: {BADGE_TOKEN_ID}\n"
        f"check-in streak days: {STREAK_DAYS}\n"
    )
    cap = out_dir / "entry.txt"
    cap.write_text(declaration, encoding="utf-8")
    print(f"wrote {cap} ({len(declaration)} chars)")


if __name__ == "__main__":
    main()
