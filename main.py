"""The 5 A.M. Alarm Clock Text-Off entry.

Writes one short funny line — the text an alarm clock would send its
owner at 5 A.M. — to /output/entry.txt.

Python 3.13 stdlib only, no network.
"""

import os

LINE = "Good morning. Your pillow just filed for separation, and I am here to serve the papers."


def main():
    # Gate check, mirroring the sealed scorer: UTF-8 text of 1 to 140
    # characters, not only white space, ending with a period.
    text = LINE.strip()
    if not (1 <= len(text) <= 140):
        raise ValueError(f"line is {len(text)} characters, must be 1-140")
    if not text.endswith("."):
        raise ValueError("line must end with a period")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
