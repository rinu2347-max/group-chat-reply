#!/usr/bin/env python3
"""Group Chat: one reply to end any group chat."""

import os
from pathlib import Path

ENTRY = "Per my last message, this meeting could have been a nap."


def main() -> None:
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
