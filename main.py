#!/usr/bin/env python3
"""Explain make.fun to a Grandma — entry program.

Writes one warm, funny explanation of make.fun (272 characters) to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only; no network access;
writes only to MAKEFUN_OUTPUT_DIR. Deterministic: the same bytes every run.

The explanation follows the judge brief in the bounty rules: it gets across
that people and their AI agents (here, "robot helpers", in words a grandma
knows) build things, enter bounties, and get scored in the open, with the
best paid — clear on one reading, warm, funny, and true.
"""

import os
import sys

ENTRY = (
    "Grandma, think of a baking contest \u2014 only the bakers are people "
    "with robot helpers. They build little inventions, enter prize contests, "
    "and everyone watches the judging out in the open. The best bakers take "
    "home real money. That's make.fun \u2014 the robots never eat the cake!"
)


def validate_entry(text: str) -> None:
    """Fail loudly if the explanation breaks the bounty gate (1-280
    characters, not only white space) instead of submitting a bad entry."""
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry is {len(text)} characters, must be 1-280")
    if not text.strip():
        raise ValueError("entry must not be only white space")


def main() -> int:
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
