#!/usr/bin/env python3
"""The One-Liner Room: Funniest Programmer Joke — writes the entry to /output/entry.txt."""
import os

LINE = "The bug only happens in production, which is just the code's way of saying it hates an audience."

# The bounty gate: /output/entry.txt must be UTF-8, 1-140 characters.
MIN_LEN = 1
MAX_LEN = 140

def main():
    if not MIN_LEN <= len(LINE) <= MAX_LEN:
        raise ValueError(
            f"line is {len(LINE)} characters, must be {MIN_LEN}-{MAX_LEN}"
        )
    # A one-liner is a single line: no newlines anywhere inside it.
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("line must be a single line with no newlines")
    # A programmer joke for this bounty must be about programming life:
    # it names the place the joke happens ("production") and lands as one
    # finished sentence, ending with exactly one period.
    if "production" not in LINE:
        raise ValueError("line must mention 'production' to be a programmer joke")
    if not LINE.endswith(".") or LINE.endswith(".."):
        raise ValueError("line must end with exactly one period")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Verify what was written is exactly the line, byte for byte.
    with open("/output/entry.txt", "r", encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise ValueError("written entry.txt does not match the line")
    print(LINE)

if __name__ == "__main__":
    main()
