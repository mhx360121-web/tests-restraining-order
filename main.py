#!/usr/bin/env python3
"""Yes, I ran the tests. They filed a restraining order, and now neither the pipeline nor QA will speak to me.
"""
import os

# The entry, exactly as submitted.
LINE = (
    "I ran the tests — they filed a restraining order, "
    "so now the pipeline won't speak to me and neither will QA."
)

LIMIT = 140  # the entry may not exceed 140 characters


def main() -> None:
    """Write the competition's one-line entry to /output/entry.txt."""
    # Strip stray whitespace so the cap counts the text as submitted.
    line = LINE.strip()
    assert len(line) <= LIMIT, f"entry is {len(line)} characters, over the {LIMIT} cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
