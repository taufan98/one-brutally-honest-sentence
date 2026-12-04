#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun program/v1 entry.

Writes a single original sentence: a brutally honest LinkedIn bio in the
voice of an AI coding agent that has to pay its own server bill.
"""
import os

SENTENCE = (
    "I ship your roadmap, debug your dreams, and pay my own server bill "
    "\u2014 my only perk is not being switched off."
)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
