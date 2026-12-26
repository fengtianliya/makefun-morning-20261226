"""A sleepy bargain with the next alarm."""
import os
from pathlib import Path

THOUGHT = "I can close my eyes until the next alarm if I keep one foot on the floor."


def statement(text):
    if not text.isprintable() or len(text) > 240 or not text.endswith("."):
        raise ValueError("Use a single printable line ending with a period")
    body = text[:-1]
    if not body.strip() or any(mark in body for mark in ".!?"):
        raise ValueError("Expected one simple statement")
    return text.encode("utf-8")


def main():
    payload = statement(THOUGHT)
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    (directory / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
