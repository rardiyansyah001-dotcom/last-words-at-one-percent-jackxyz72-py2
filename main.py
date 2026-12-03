#!/usr/bin/env python3
"""Last Words at One Percent - a phone battery's last words at 1%.

The program writes exactly one line of plain text to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

LINE = "Your login code was 482913. I took it to the grave."


def gate(text):
    """The harness gate: 1-200 chars, a single line, not whitespace-only."""
    if not 1 <= len(text) <= 200:
        raise SystemExit("entry must be 1-200 characters")
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.strip():
        raise SystemExit("entry must not be whitespace-only")
    return text


def main():
    line = gate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
