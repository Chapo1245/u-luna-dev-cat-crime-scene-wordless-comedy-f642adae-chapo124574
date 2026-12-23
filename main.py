#!/usr/bin/env python3
"""Cat Crime Scene: Wordless Comedy.

Copies the bundled wordless illustration (entry.png, 1024x1024) to
/output/entry.png for the judge. Standard library only.
"""
import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    size = os.path.getsize(dst)
    if size > 1048576:
        raise SystemExit(f"entry.png too large: {size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
