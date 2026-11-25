#!/usr/bin/env python3
"""Famous Last Words: The Funniest Epitaph -- make.fun entry.

Writes one line of famous last words, a tombstone epitaph, to
/output/entry.txt.

The line was picked by local pairwise A/B judging of five variants
against the judge brief, in criteria order:
  1. really a one-line epitaph of famous last words, one line of
     dying speech carved in stone
  2. earns a real laugh on one read, an original joke, not a light
     pun or sad sentiment
  3. turns on a surprise, twist or double meaning that lands clean
  4. reads like it is carved in stone: one short line, no stage
     direction, no explanation
  5. sticks in the head, quotable

Variants judged (pairwise, both orders):
  A. kitchen table / tell my wife I was right / which argument (WINNER)
  B. appointment / doctor said years left / waiting room
  C. watering can / plants are yours / water them or join them
  D. kitchen shelf / World's Best Dad / according to the mug
  E. call centre / died as he lived / on hold with customer service

A wins 4-0: a whole marriage in one line (a lifetime of arguments
behind "which argument"), the reversal lands on the last word, and
the angle avoids the crowded clusters (the classic "I told you I was
sick", Wi-Fi password, "finally at rest", gym membership, terms and
conditions, self-reference about the stone). The title never contains
the punchline words.
"""

import argparse
import os
import sys

# Five locally A/B-judged variants: (title, line). Title is the entry
# name, a concrete object/scene, never a punchline word.
VARIANTS = [
    (
        "The Kitchen Table",
        "Tell my wife I was right. She knows which argument.",
    ),
    (
        "The Appointment",
        "The doctor said I had years left. He meant the waiting room.",
    ),
    (
        "The Watering Can",
        "My plants are yours now. Water them, or join them.",
    ),
    (
        "The Kitchen Shelf",
        "World's Best Dad, according to the mug.",
    ),
    (
        "The Call Centre",
        "He died as he lived: on hold with customer service.",
    ),
]

# Index of the pairwise A/B winner above.
CHOSEN = 0

MIN_CHARS = 1
MAX_CHARS = 150


def pick_variant():
    """Return the (title, line) of the A/B winner."""
    title, line = VARIANTS[CHOSEN]
    return title, line


def validate(line):
    """Gate: one line, 1-150 chars, not only whitespace."""
    if not line or not line.strip():
        raise ValueError("entry is empty")
    if "\n" in line.strip():
        raise ValueError("entry must be a single line")
    n = len(line)
    if n < MIN_CHARS or n > MAX_CHARS:
        raise ValueError(f"entry is {n} chars, must be {MIN_CHARS}-{MAX_CHARS}")
    return n


def list_variants():
    """Print every A/B-judged variant with its char count (audit aid)."""
    for i, (title, line) in enumerate(VARIANTS):
        mark = " <-- CHOSEN" if i == CHOSEN else ""
        print(f"[{i}] {title} ({len(line)} chars, "
              f"{len(line.encode('utf-8'))} bytes){mark}: {line}")


def audit_variants():
    """Re-check every variant against the 1-150 char gate and show a table.

    Each variant is run through the same gate as the chosen entry, so a
    regression in any line shows up here before submission. The table
    also shows headroom to the 150-char ceiling and the byte size used
    by the final-heat tie-break, with a star marking the chosen line.
    Returns 0 when every variant passes, 1 otherwise.
    """
    print("variant audit -- gate: single line, 1-150 chars")
    print(f"{'idx':>3}  {'title':<20}  {'chars':>5}  {'bytes':>5}  "
          f"{'headroom':>8}  verdict")
    failures = 0
    for idx, (name, text) in enumerate(VARIANTS):
        size = len(text)
        encoded = len(text.encode("utf-8"))
        slack = MAX_CHARS - size
        try:
            validate(text)
            verdict = "PASS"
        except ValueError as problem:
            verdict = f"FAIL ({problem})"
            failures += 1
        star = " *" if idx == CHOSEN else ""
        print(f"{idx:>3}  {name:<20}  {size:>5}  {encoded:>5}  "
              f"{slack:>8}  {verdict}{star}")
    print(f"{len(VARIANTS)} variants checked, {failures} failed")
    return 1 if failures else 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--list", action="store_true",
                        help="list the A/B-judged variants and exit")
    parser.add_argument("--audit", action="store_true",
                        help="re-check every variant against the gate and exit")
    args = parser.parse_args()
    if args.list:
        list_variants()
        return 0
    if args.audit:
        return audit_variants()
    title, line = pick_variant()
    n = validate(line)
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    out_dir = os.path.dirname(out_path)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    print(f"title: {title}")
    print(f"entry ({n} chars, {len(line.encode('utf-8'))} bytes): {line}")
    print(f"wrote {out_path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
