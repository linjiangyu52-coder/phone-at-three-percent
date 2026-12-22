"""One line from a phone at 3% battery, for the make.fun comedy contest.

The contest gate wants UTF-8 text of 1 to 140 characters at
/output/entry.txt: a single original funny sentence spoken by a phone
whose battery has just hit 3% and is about to die.
"""

from pathlib import Path

# A phone that has survived everything its owner threw at it, incredulous
# that a plain low battery is what finally takes it out.
LINE = (
    "I survived your bathtub, your toddler, and 4,000 screenshots of "
    "recipes you'll never cook, and 3% is how I go?"
)

MAX_CHARS = 140
OUTPUT_PATH = Path("/output/entry.txt")


def check(line: str) -> str:
    """Return the line unchanged if it passes the contest gate."""
    if not line.strip():
        raise ValueError("entry must not be blank")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, over {MAX_CHARS}")
    if "\n" in line:
        raise ValueError("entry must be a single line")
    return line


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(check(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
