# SPDX-License-Identifier: MIT
"""The Pillow's Alibi: One Funny Line — make.fun text entry.

Reads the final line from line.txt (resolved relative to this file),
prints it, and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt so the
judge can read exactly the intended text.
"""

import os
from pathlib import Path


def main() -> None:
    base = Path(__file__).resolve().parent
    line = (base / "line.txt").read_text(encoding="utf-8").strip()
    assert 1 <= len(line) <= 160, f"line must be 1-160 chars, got {len(line)}"
    print(line)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "./output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
