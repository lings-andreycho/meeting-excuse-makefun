"""The Funniest Excuse for Missing a Meeting.

Writes one English sentence to /output/entry.txt: an excuse an
employee could actually say to their boss after forgetting a meeting.
The brief caps the line at 20 words; the gate caps the file at
150 characters.
"""

import os

# The twist: punctuality so aggressive it landed on the wrong day,
# delivered deadpan, then reviewed like it was a triumph.
LINE = (
    "Sorry, I was so determined not to be late that I attended "
    "yesterday's meeting instead, great meeting by the way."
)


def output_path():
    """Return where the entry text belongs in this environment."""
    folder = "/output" if os.path.isdir("/output") else "."
    return os.path.join(folder, "entry.txt")


def main():
    words = LINE.split()
    if not 1 <= len(words) <= 20:
        raise ValueError(f"entry line is {len(words)} words, limit is 20")
    if not 1 <= len(LINE) <= 150:
        raise ValueError(f"entry line is {len(LINE)} characters, limit is 150")
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(path)
    print(LINE)


if __name__ == "__main__":
    main()
