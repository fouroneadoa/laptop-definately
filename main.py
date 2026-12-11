#!/usr/bin/env python3
"""Write one dying-laptop line to the output directory."""

import os
from pathlib import Path

LINE = (
    "At 1%, I autocorrected 'definately' 19 times. "
    "You're on your own now, definately."
)


def output_dir() -> Path:
    for name in ("MAKEFUN_OUTPUT_DIR", "OUT_DIR"):
        value = os.environ.get(name)
        if value:
            return Path(value)
    return Path("/output")


def main() -> None:
    assert 1 <= len(LINE) <= 120
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
