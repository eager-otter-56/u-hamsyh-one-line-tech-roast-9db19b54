#!/usr/bin/env python3
"""One-Line Tech Roast: write the entry line to entry.txt in MAKEFUN_OUTPUT_DIR."""
import os

ENTRY_TEXT = (
    "My AI burned 38,204 tokens asking my permission to help me, "
    "then used its one free action to book a meeting about the permissions."
)


def main() -> None:
    # Gate self-check: 1-160 chars, one line, not only white space.
    assert 1 <= len(ENTRY_TEXT) <= 160, len(ENTRY_TEXT)
    assert ENTRY_TEXT.strip() and "\n" not in ENTRY_TEXT
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
