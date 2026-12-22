#!/usr/bin/env python3
"""Funniest One-Line Excuse for Forgetting to Reply.

Validates the bundled entry.txt (exactly one line, 1-200 characters),
writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
plus the local output/ folder as a fallback target, verifies each write
by reading it back, and prints the entry as exactly one line on stdout.
Each target is best-effort: an OSError on one target does not stop the
others, and the exit code is 0 as long as at least one target succeeds.
Standard library only.
"""

import os
import sys
from pathlib import Path

SCRIPT_DIR = Path(__file__).resolve().parent


def load_entry() -> str:
    """Read and validate the entry from the first source that exists."""
    candidates = [SCRIPT_DIR / "output" / "entry.txt", SCRIPT_DIR / "entry.txt"]
    for path in candidates:
        try:
            raw = path.read_text(encoding="utf-8")
        except OSError:
            continue
        entry = raw.rstrip("\r\n")
        lines = entry.splitlines()
        if len(lines) != 1 or not lines[0].strip():
            raise ValueError(f"{path}: entry must be exactly one non-empty line")
        entry = lines[0]
        if not 1 <= len(entry) <= 200:
            raise ValueError(
                f"{path}: entry is {len(entry)} characters, must be 1-200"
            )
        return entry
    raise FileNotFoundError("entry.txt not found next to main.py or in output/")


def write_target(target: Path, entry: str) -> bool:
    """Write entry to one target and verify by readback. Best-effort."""
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(entry + "\n", encoding="utf-8")
        readback = target.read_text(encoding="utf-8").rstrip("\r\n")
        if readback != entry:
            print(f"warning: readback mismatch for {target}", file=sys.stderr)
            return False
        return True
    except OSError as exc:
        print(f"warning: could not write {target}: {exc}", file=sys.stderr)
        return False


def main() -> int:
    try:
        entry = load_entry()
    except (OSError, ValueError) as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    targets = [Path(output_dir) / "entry.txt", SCRIPT_DIR / "output" / "entry.txt"]

    # De-duplicate while preserving order (env may point at local output/).
    seen = set()
    unique_targets = []
    for target in targets:
        key = str(target)
        if key not in seen:
            seen.add(key)
            unique_targets.append(target)

    successes = sum(1 for target in unique_targets if write_target(target, entry))

    print(entry)  # stdout: exactly one line
    return 0 if successes >= 1 else 1


if __name__ == "__main__":
    sys.exit(main())
