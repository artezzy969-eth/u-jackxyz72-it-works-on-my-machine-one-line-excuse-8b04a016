#!/usr/bin/env python3
"""Write the entry line for the make.fun bounty
"It Works on My Machine: One Line Excuse" to /output/entry.txt.

Stdlib only. The line is a single sentence, written exactly as-is
with no trailing newline. It is one specific confession: the real
API key lived in a .env that was never committed, so the demo died
at 9 a.m. in front of the client.
"""

import os
import tempfile
from pathlib import Path

LINE = "It works on my machine \u2014 the .env with the real API key was never committed, and the demo died at 9 a.m. in front of the client."

OUTPUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = OUTPUT_DIR / "entry.txt"
    with tempfile.NamedTemporaryFile(
        "w", encoding="utf-8", newline="", dir=OUTPUT_DIR, delete=False
    ) as tmp:
        tmp.write(LINE)
        tmp_path = Path(tmp.name)
    tmp_path.chmod(0o644)
    tmp_path.replace(path)
    path.chmod(0o644)


if __name__ == "__main__":
    main()
