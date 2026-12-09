#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — make.fun bounty entry.

Writes the entry line to /output/entry.txt. Deterministic, no network.
"""
import os

# Single-line entry: the sealed gate requires 1-280 characters (this line is 278).

LINE = "Mix 10ml jojoba oil, 3 drops bergamot, 2 mandarin, 2 orange blossom, 2 Turkish rose, 2 jasmine, 1 ylang ylang, 1 mimosa, 1 patchouli, 1 vetiver, 1 tonka, 1 vanilla, 1 white musk, 1 opoponax. Shake in dark glass; macerate 4 weeks, shake weekly. Patch-test; never apply undiluted."

def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
