#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December -- make.fun entry.

Writes one exact price call plus one sentence of reasoning to
$MAKEFUN_OUTPUT_DIR/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "Bitcoin closes at $44,318 on 7 December. "
    "The bounce off the $41,689 capitulation low stalls under the "
    "$45,937.50 December 5 high while spot ETF outflows of $1.25 "
    "billion over two sessions keep sellers in control."
)


def main():
    # Gate check, mirroring the sealed scorer: UTF-8 text, 1-240 chars.
    text = ENTRY.encode("utf-8").decode("utf-8")
    assert 1 <= len(text) <= 240, "entry must be 1-240 characters"
    assert text.strip(), "entry must not be only white space"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8") as f:
        assert f.read() == text, "read-back mismatch"
    print("wrote", path, len(text), "chars")


if __name__ == "__main__":
    main()
