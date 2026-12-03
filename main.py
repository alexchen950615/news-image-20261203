#!/usr/bin/env python3
"""news-image-20261203: reproduce the entry image.

Copies the hand-drawn entry.png (next to this script) into the output
directory (MAKEFUN_OUTPUT_DIR, default "output") as entry.png.
Python 3.13 standard library only.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def sha256_of(path: str) -> str:
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    src = os.path.join(HERE, "entry.png")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    # Verify the copy is byte-identical to the source image.
    if sha256_of(src) != sha256_of(dst):
        print("error: copied entry.png does not match source", file=sys.stderr)
        return 1
    print(f"wrote {dst} (sha256 {sha256_of(dst)[:16]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
