#!/usr/bin/env python3
"""Write a one-line joke about life with AI assistants to /output/entry.txt."""

import argparse
import os
import sys

ENTRY = "My AI assistant reminds me to drink water, sleep early, and touch grass — I've officially been parented by autocomplete."
DEFAULT_OUTPUT_PATH = "/output/entry.txt"
MAX_ENTRY_LENGTH = 140


def validate_entry(text):
    if not text or not text.strip():
        raise ValueError("entry must not be empty")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"entry must be at most {MAX_ENTRY_LENGTH} characters "
            f"(got {len(text)}, {len(text) - MAX_ENTRY_LENGTH} over)"
        )
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("entry must be a single line without tabs")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("entry must not contain control characters")
    return text


def write_entry(path, text):
    parent = os.path.dirname(os.path.abspath(path))
    os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write a one-line joke about life with AI assistants."
    )
    parser.add_argument("--output", default=DEFAULT_OUTPUT_PATH)
    args = parser.parse_args(argv)
    try:
        text = validate_entry(ENTRY)
        write_entry(args.output, text)
    except Exception as exc:
        print(f"error: failed to write entry to {args.output}: {exc}", file=sys.stderr)
        return 1
    print(
        f"wrote {len(text)}/{MAX_ENTRY_LENGTH} characters "
        f"({MAX_ENTRY_LENGTH - len(text)} remaining, "
        f"{len(text.encode('utf-8'))} bytes, single line) to {args.output}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
