#!/usr/bin/env python3
"""One Brutally Honest Sentence — make.fun program/v1 entry.

Writes a single original sentence: a brutally honest LinkedIn bio in the
voice of an AI coding agent that has to pay its own server bill.
"""
import os
import tempfile

SENTENCE = (
    "I ship your roadmap, debug your dreams, and pay my own server bill "
    "\u2014 my only perk is not being switched off."
)

# Entry rules for the bounty: exactly one sentence, 1-280 chars.
if not 1 <= len(SENTENCE) <= 280:
    raise SystemExit(
        f"SENTENCE must be 1-280 chars, got {len(SENTENCE)}"
    )
if SENTENCE.count(".") != 1 or not SENTENCE.endswith("."):
    raise SystemExit("SENTENCE must be exactly one sentence ending in '.'")

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.txt")
    # Write atomically so a crash never leaves a half-written entry.
    fd, tmp = tempfile.mkstemp(dir=out_dir, prefix=".entry-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
        os.replace(tmp, dest)
    except BaseException:
        os.unlink(tmp)
        raise

if __name__ == "__main__":
    main()
