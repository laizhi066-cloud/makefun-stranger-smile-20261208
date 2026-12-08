"""Stranger Smile entry: one sentence, written to /output/entry.txt."""
from pathlib import Path

# 153 chars, single sentence.
ENTRY = "Somewhere between your third coffee and your seventeenth open tab, you still held the door for a stranger, and that tiny decency just fixed my whole day."



def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
