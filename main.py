"""One-line entry: writes the line to /output/entry.txt and prints it."""

import os

LINE = "Restart required to install updates: we waited until 40 tabs were open and 'Untitled (47)' was unsaved, all to move one icon two pixels. [Now] [Now, but crying]"


def main():
    assert 1 <= len(LINE) <= 199 and "\n" not in LINE
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
