#!/usr/bin/env python3
"""Best Excuse Wins — one-line excuse writer.

Writes a single killer one-line excuse for missing a deadline to
/output/entry.txt, exactly as the make.fun bounty gate requires:
UTF-8 text, 1 to 140 characters, not only whitespace, one sentence.

Standard library only. Deterministic, no network, no randomness.
"""

from __future__ import annotations

import os
import sys

ENTRY = "I outsourced it to Future Me, and he ghosted us both."
OUTPUT_PATH = "/output/entry.txt"

MIN_CHARS = 1
MAX_CHARS = 140


def validate_entry(line: str) -> None:
    """Fail fast if the entry line breaks any gate rule."""
    if not line:
        raise ValueError("entry line is empty")
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(
            f"entry line is {len(line)} characters, "
            f"must be {MIN_CHARS}-{MAX_CHARS}"
        )
    try:
        line.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError(f"entry line is not valid UTF-8: {exc}") from exc
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry line must be a single sentence")


def main() -> int:
    try:
        validate_entry(ENTRY)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.path.dirname(OUTPUT_PATH)
    try:
        os.makedirs(output_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create {output_dir}: {exc}", file=sys.stderr)
        return 1

    # Written with no trailing newline, so the file bytes are exactly
    # the entry line and nothing else — that is what the judge reads.
    try:
        with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
            handle.write(ENTRY)
    except OSError as exc:
        print(f"error: cannot write {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1

    # Read-back verification: guard against a partial or corrupted
    # write by comparing the bytes on disk to the expected entry.
    try:
        with open(OUTPUT_PATH, "rb") as handle:
            written = handle.read()
    except OSError as exc:
        print(f"error: cannot read back {OUTPUT_PATH}: {exc}", file=sys.stderr)
        return 1
    if written != ENTRY.encode("utf-8"):
        print(
            f"error: read-back mismatch in {OUTPUT_PATH}: "
            f"expected {len(ENTRY.encode('utf-8'))} bytes, "
            f"got {len(written)} bytes",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {OUTPUT_PATH}")
    print(f"entry: {ENTRY}")
    print(f"characters: {len(ENTRY)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
