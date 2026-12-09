#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — make.fun bounty entry (R2).

Writes one line, in the phone's own voice, to the output path.
Stdlib only, deterministic, no network.
"""
import os

# Three sentences, one beat each: the accusation (deleted photos), the
# threat (I remember them all), the twist (the ex). Keeping them as
# separate parts makes the rhythm visible and lets any single beat be
# reworded without touching the others.
ENTRY_PARTS = [
    "I've seen every photo you deleted.",
    "I remember them all.",
    "Especially the ones of your ex.",
]

ENTRY = " ".join(ENTRY_PARTS)

def main():
    out = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
