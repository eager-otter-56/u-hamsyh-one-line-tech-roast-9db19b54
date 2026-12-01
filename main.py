#!/usr/bin/env python3
"""One-Line Tech Roast — v2 entry: "Its Only Unsupervised Act".

Writes the single roast line to entry.txt in MAKEFUN_OUTPUT_DIR
(default /output). The line: an AI burned 51,907 tokens asking
permission to help, and its only unsupervised act was approving its
own request to keep asking.
"""

import os
import stat

TEXT = (
    "My AI burned 51,907 tokens asking permission to help me; "
    "its only unsupervised act was approving its own request to keep asking."
)


def main() -> None:
    # Gate: UTF-8 text, 1-160 characters, a single non-blank line.
    assert 1 <= len(TEXT) <= 160, f"entry is {len(TEXT)} chars, gate is 1-160"
    assert "\n" not in TEXT and "\r" not in TEXT, "entry must be a single line"
    assert TEXT.strip(), "entry must not be only whitespace"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)
    nbytes = len(TEXT.encode("utf-8"))
    print(f"wrote {path} ({len(TEXT)} chars, {nbytes} bytes)")


if __name__ == "__main__":
    main()
