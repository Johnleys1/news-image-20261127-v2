#!/usr/bin/env python3
"""Copy the entry image into the grader's output directory.

Standard library only: nothing is installed before this runs. The image
lives beside this file as entry.png; the grader sets MAKEFUN_OUTPUT_DIR.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
TARGET = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "out")) / "entry.png"


def main():
    # Both grader runs must produce the same bytes: a plain copy does.
    TARGET.parent.mkdir(parents=True, exist_ok=True)
    shutil.copyfile(SOURCE, TARGET)


if __name__ == "__main__":
    main()
