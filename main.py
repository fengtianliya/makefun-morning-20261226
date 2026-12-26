"""A commuter does the breakfast math."""
import os
from pathlib import Path

THOUGHT = "I can still catch the 8:12 if I eat my toast over the sink."


def main():
    if len(THOUGHT) > 240 or THOUGHT.count(".") != 1 or len(THOUGHT.splitlines()) != 1:
        raise ValueError("Expected one sentence of at most 240 characters")
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(THOUGHT.encode("utf-8"))


if __name__ == "__main__":
    main()
