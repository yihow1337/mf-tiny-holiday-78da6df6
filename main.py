#!/usr/bin/env python3
"""Write this entry's tiny invented holiday to the competition output dir.

The text is kept beside this file in entry.txt and copied out verbatim, so
every run writes identical bytes: 116 characters, no trailing newline.
"""

import os
import pathlib

HERE = pathlib.Path(__file__).resolve().parent


def main() -> None:
    text = (HERE / "entry.txt").read_text(encoding="utf-8").strip()
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
