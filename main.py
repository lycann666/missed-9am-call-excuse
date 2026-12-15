#!/usr/bin/env python3
"""Write the one-line excuse entry to entry.txt."""

import os
from pathlib import Path

ENTRY = "Sorry I missed the 9 AM call — I locked myself out taking the trash out, in socks, holding only a banana."


def output_dir() -> Path:
    """Pick where entry.txt goes, in priority order.

    1. $MAKEFUN_OUTPUT_DIR, when the runner sets it (authoritative).
    2. /output, when that directory already exists and is writable
       (the conventional mount point in the judging environment).
    3. A local output/ directory next to the working directory,
       so a plain `python3 main.py` still works anywhere.
    """
    env = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if env:
        return Path(env)
    shared = Path("/output")
    if shared.is_dir() and os.access(shared, os.W_OK):
        return shared
    return Path("output")


def validate(entry: str) -> None:
    """Enforce the bounty gate: 1-120 characters, exactly one line."""
    if not 1 <= len(entry) <= 120:
        raise ValueError(f"entry must be 1-120 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")


def main() -> None:
    validate(ENTRY)
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    path = target_dir / "entry.txt"
    path.write_text(ENTRY + "\n", encoding="utf-8")

    # Round-trip check: what is on disk must be the entry, byte for byte
    # apart from the single trailing newline.
    written = path.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise RuntimeError(f"round-trip mismatch in {path}: {written!r}")
    validate(written.rstrip("\n"))

    print(path)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
