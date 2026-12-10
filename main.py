#!/usr/bin/env python3
"""I did run the tests. They filed a restraining order, and now neither the pipeline nor QA will speak to me.
"""
import os

LINE = "I ran the tests — they filed a restraining order, so now the pipeline won't speak to me and neither will QA."

LIMIT = 140  # the competition caps the entry at 140 characters


def main() -> None:
    line = LINE.strip()
    assert len(line) <= LIMIT, f"entry is {len(line)} characters, over the {LIMIT} cap"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
