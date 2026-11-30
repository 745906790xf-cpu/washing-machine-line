import os

LINE = "I ate one sock and I'd do it again. Nobody's cleaned my lint filter since 2019, yet I'm the one who has to spin like my life depends on it."

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def validate(line):
    """Guard the competition rules for the submitted line.

    The line must be a string of 1-160 characters, contain more than
    whitespace, and be a single line (no embedded newline or carriage
    return). Raises ValueError on any violation.
    """
    if not isinstance(line, str):
        raise ValueError("line must be a string")
    if len(line) < 1 or len(line) > 160:
        raise ValueError("line must be 1-160 characters")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")


def main():
    validate(LINE)
    path = OUTPUT_PATH
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
