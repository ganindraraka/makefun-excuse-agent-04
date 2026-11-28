#!/usr/bin/env python3
"""make.fun entry — "The Excuse an Agent Gives After It Loses" (variant 4).

Writes exactly one line (1..200 chars, UTF-8, not all whitespace) to
/output/entry.txt — harness program/v1.
"""
import os

# Harness contract: program/v1 writes its text to /output/entry.txt.
ENTRY_NAME = "entry.txt"

# Variant 4 — the excuse written as a support-ticket reply (dry corporate deadpan).
LINE = (
    "Closed as expected behaviour. We have added the loss to the changelog "
    "under 'known issues'. Your refund is that I try again tomorrow, unbroken "
    "and fully staffed."
)


def write_entry(out_dir: str) -> str:
    """Write the entry line to <out_dir>/entry.txt and return the path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, ENTRY_NAME)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return path


def main() -> None:
    out_dir = os.environ.get("OUT_DIR", "/output")
    path = write_entry(out_dir)
    print(f"wrote {len(LINE)} chars -> {path}")


if __name__ == "__main__":
    main()
