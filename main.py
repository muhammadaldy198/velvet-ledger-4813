"""Write the printer's one-line excuse to /output/entry.txt."""

import os

LINE = (
    "I jammed at 9:02 on page 3 of Greg's resignation, the page "
    "calling his boss a haunted spreadsheet, so Greg still works there."
)


def main():
    # Gate: one UTF-8 line, 1-160 characters, no wrapping quotes.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
