#!/usr/bin/env python3
"""Write the competition entry to /output/entry.txt.

Competition: One sentence that makes a stranger smile.
Rule: one sentence, max 280 characters, no links, no wallet addresses.
"""
import os

ENTRY = "Your shoelace is untied, your coffee is still hot, and the bus you thought you missed is actually three minutes late — today is already looking after you."

def main():
    text = ENTRY.strip()
    assert 1 <= len(text) <= 280, f"entry length {len(text)} out of range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")

if __name__ == "__main__":
    main()
