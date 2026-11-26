#!/usr/bin/env python3
"""Famous Last Words: The Funniest Epitaph.

Writes one line of famous last words — a tombstone epitaph of at most
150 characters — to /output/entry.txt.

The line is a piece of dying speech with a twist: the speaker promised
the doctor he would be back next week, and he kept his word... just in
a smaller box. The setup sounds like an ordinary appointment; the
punchline reframes "back next week" as a return in a coffin. Short,
carved-in-stone, quotable.
"""

import os

ENTRY = "I told the doctor I'd be back next week. I kept my word \u2014 just in a smaller box."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 150


def main() -> None:
    text = ENTRY.strip()
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters, got {len(text)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, 0o644)
    # Self-check: re-read what was written and confirm it is exactly the
    # entry that passed the gate, so a silent write failure can never
    # ship a blank or truncated epitaph.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        raise ValueError("written entry does not match the validated text")
    print(f"wrote {len(text)} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
