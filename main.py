#!/usr/bin/env python3
"""Cookie Rescue at 11:58 PM: a one-line excuse, at most 120 characters.

Deterministic, standard-library only, no network, no brands, no links.
Writes $MAKEFUN_OUTPUT_DIR/entry.txt (fallback /output/entry.txt),
validates every gate rule in code, and verifies the bytes on disk.
"""

import os
import sys
from pathlib import Path

MAXIMUM = 120

# The crime scene, measured precisely.
TIME_OF_RESCUE = "11:58 PM"
EMPTY_SPOTS = 23
REGRETS = 0


def excuse() -> str:
    return (
        f"At {TIME_OF_RESCUE} the last cookie looked lonely with "
        f"{EMPTY_SPOTS} empty spots beside it, so I gave it a warm "
        f"home and {REGRETS if REGRETS else 'zero'} regrets."
    )


def gate(line: str) -> None:
    if not line.strip():
        raise ValueError("blank excuse")
    if len(line.splitlines()) != 1:
        raise ValueError("one line only")
    if len(line) > MAXIMUM:
        raise ValueError(f"{len(line)} chars, gate is {MAXIMUM}")
    lowered = line.lower()
    if "http" in lowered or "www." in lowered:
        raise ValueError("links are banned")
    if "cookie" not in lowered:
        raise ValueError("the excuse must mention the cookie")
    if line != line.strip() or "  " in line:
        raise ValueError("no stray or doubled whitespace")


def main() -> int:
    line = excuse()
    gate(line)
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    target = directory / "entry.txt"
    blob = line.encode("utf-8")
    target.write_bytes(blob)
    if target.read_bytes() != blob:
        raise RuntimeError("entry.txt does not match the excuse byte-for-byte")
    print(f"excuse delivered: {len(line)}/{MAXIMUM} chars -> {target}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
