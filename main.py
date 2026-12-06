"""Entry for the make.fun bounty "Machine-Written Warning Labels, One Line Each"

Writes the entry line to /output/entry.txt (UTF-8).
"""

from pathlib import Path

ENTRY = "WARNING: This machine may confidently explain things it has never done, in a tone that sounds like it has."


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
