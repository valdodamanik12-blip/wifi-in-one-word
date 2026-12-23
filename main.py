#!/usr/bin/env python3
"""One word for Wi-Fi speed right now, plus a note of at most eight words."""
import os

ENTRY = "Pigeon-powered — A pigeon delivered this page, then demanded overtime."


def main():
    assert 1 <= len(ENTRY) <= 180
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
    except OSError:
        out = "entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
