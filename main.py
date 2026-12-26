"""Emit a single UTF-8 contest entry."""
from os import getenv
from pathlib import Path

LINE = 'I can still catch the 8:12 if I eat this over the sink.'

if __name__ == "__main__":
    out = Path(getenv("MAKEFUN_OUTPUT_DIR") or "/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_bytes(LINE.encode("utf-8"))
