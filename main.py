#!/usr/bin/env python3
"""Copy the single-line entry to the output directory.

Reads entry.txt beside this script (script-relative, never cwd-relative),
validates it is 1-199 characters and not only whitespace, and writes it
plus a trailing newline to $MAKEFUN_OUTPUT_DIR/entry.txt or /output/entry.txt.
"""
import os
import sys
from pathlib import Path


def main() -> int:
    script_dir = Path(__file__).resolve().parent
    source = script_dir / "entry.txt"
    if not source.is_file():
        print(f"error: entry file not found: {source}", file=sys.stderr)
        return 1
    try:
        text = source.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        print(f"error: entry file is not valid UTF-8 ({exc})", file=sys.stderr)
        return 1
    line = text.strip()
    if not line:
        print("error: entry is blank (only whitespace)", file=sys.stderr)
        return 1
    # Character count is in Unicode code points, matching the 1-199 gate.
    if len(line) < 1 or len(line) > 199:
        print(
            f"error: entry is {len(line)} characters; must be 1-199 characters",
            file=sys.stderr,
        )
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry must be a single line (found a line break)", file=sys.stderr)
        return 1
    if any(ord(ch) < 32 for ch in line):
        print("error: entry contains a control character", file=sys.stderr)
        return 1
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
