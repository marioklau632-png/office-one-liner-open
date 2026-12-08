"""Writes the competition entry text to /output/entry.txt."""

import os

ENTRY = 'I set my Slack status to "in a meeting" so I could finally do the work the meeting was about.\n'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
