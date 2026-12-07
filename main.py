"""GPS one-liner entry for make.fun.

Writes exactly one joke line — the voice of a navigation unit speaking to
a driver who is completely lost — to entry.txt.
"""

import os
from pathlib import Path

JOKE = (
    "You have arrived at your destination: a field of cows. "
    "The cows look confused. I am not. Please enjoy your stay."
)


def output_path() -> Path:
    """Resolve the output directory from the environment, defaulting to /output."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(base) / "entry.txt"


def check_line(line: str) -> None:
    """Refuse anything that is not a single short line of text."""
    if not line.strip():
        raise ValueError("joke line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("joke line must be a single line")
    if not 1 <= len(line) <= 200:
        raise ValueError("joke line must be 1-200 characters")


def main() -> None:
    check_line(JOKE)
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_bytes(JOKE.encode("utf-8"))
    # Read the file back and confirm the bytes on disk are exactly the
    # line above, so the grader sees the same joke every run.
    if target.read_bytes() != JOKE.encode("utf-8"):
        raise ValueError("round-trip mismatch: entry on disk differs")
    print(target)


if __name__ == "__main__":
    main()
