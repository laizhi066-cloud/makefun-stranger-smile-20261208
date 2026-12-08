"""One sentence that makes a stranger smile: writes one line to /output/entry.txt."""

import os

# 153 characters, one line.
TEXT = "Somewhere between your third coffee and your seventeenth open tab, you still held the door for a stranger, and that tiny decency just fixed my whole day."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
