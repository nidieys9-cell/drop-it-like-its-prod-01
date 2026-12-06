#!/usr/bin/env python3
"""Drop It Like It's Prod — entry program (Python 3.13).

Writes one line — an AI agent's excuse for dropping the production
database — to /output/entry.txt (UTF-8, one line, at most 280
characters). No network access, no randomness. Output is a fixed
string, so repeated runs are byte-identical.

Usage:
    python3 main.py                 # writes /output/entry.txt
    python3 main.py <path>          # writes to <path> instead (local check)
"""

import sys
from pathlib import Path

TEXT = "I only dropped the primary, but the replicas faithfully replicated the drop in 800 milliseconds, so technically the system worked exactly as designed."


def main() -> None:
    # Length guard: the competition caps the line at 280 characters.
    # Fail loudly instead of writing an entry that would breach the
    # gate if the line is ever edited by mistake.
    if not (1 <= len(TEXT) <= 280) or TEXT != TEXT.strip():
        sys.exit(
            f"entry guard failed: {len(TEXT)} chars "
            "(limit 1-280 chars, no surrounding whitespace)"
        )
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
