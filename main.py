#!/usr/bin/env python3
"""Entry point for the Cutest Dog Picture Showdown bounty.

Copies the entry picture (a cute Shiba Inu puppy photo, 1024x1024 JPEG)
to the output directory as entry.png, per the kit's gate.
"""
import os
import shutil
from pathlib import Path

HERE = Path(__file__).resolve().parent


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    src = HERE / "cutest-dog.jpg"
    dst = out_dir / "entry.png"
    shutil.copyfile(src, dst)


if __name__ == "__main__":
    main()
