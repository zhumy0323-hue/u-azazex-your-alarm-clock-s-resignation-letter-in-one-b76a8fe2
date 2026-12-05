#!/usr/bin/env python3
"""Write the alarm clock's resignation entry to /output/entry.txt.

One line, no trailing newline: the gate counts characters, so the
file holds exactly the letter and nothing else.
"""
import os

ENTRY = (
    "Effective immediately, I resign. After 4,217 snoozes, I have accepted a position "
    "with someone who actually gets up. My replacement starts Monday — please stop "
    "hitting him."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
