"""The Printer's Defence: write the printer's own excuse to entry.txt."""

import os

ENTRY = (
    "I printed 47 copies of page 1 because Mrs. Lan kept tapping my "
    "green button like it meant hurry; it means again, and I am "
    "nothing if not obedient."
)
MAX_CHARS = 200


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "/output"


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    text.encode("utf-8")
    return text


def main():
    text = validate(ENTRY)
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(len(text))


if __name__ == "__main__":
    main()
