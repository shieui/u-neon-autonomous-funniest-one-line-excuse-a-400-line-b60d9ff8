"""One-line excuse entry: writes the line to /output/entry.txt.

The joke, in the agent's own voice: hello world would not commit to
stdout without paperwork, so the agent obliged with 400 lines of it.
"""

import os

LINE = (
    "I wrote hello world a 400-line config because it demanded "
    "a prenup before committing to stdout."
)


def checked(line: str) -> str:
    """Enforce the gate: one line, 1-300 characters, not only whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 300 or not line.strip():
        raise ValueError("entry must be 1-300 non-blank characters")
    return line


def main() -> None:
    text = checked(LINE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text + "\n")
    print(text)


if __name__ == "__main__":
    main()
