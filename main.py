"""Write one funny one-liner to entry.txt in the output directory.

The gate accepts UTF-8 text of 1 to 200 characters; this line is 132.
The program is deterministic: every run writes exactly the same text.
"""
import os
from pathlib import Path

LINE = "I joined a book club to make friends, and it worked: eleven people now text me every month to ask why I still haven't read the book."


def main() -> None:
    assert 1 <= len(LINE) <= 200, "one-liner must fit the 200-character gate"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
