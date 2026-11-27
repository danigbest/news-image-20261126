"""Entrypoint for the grader: copy the rendered poster to the output dir.

Stdlib only. The grader runs `python3 -P -s main.py` with
MAKEFUN_OUTPUT_DIR set to a writable directory.
"""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "output", "entry.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        raise SystemExit("MAKEFUN_OUTPUT_DIR is not set")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    print("copied", SRC, "->", dest)


if __name__ == "__main__":
    main()
