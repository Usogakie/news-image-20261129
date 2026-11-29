#!/usr/bin/env python3
"""Deliver the 29 November 2026 front page as the entry image.

The entry is one newspaper front page summing up the world news of
Sunday 29 November 2026: Spain's snap general election, Netanyahu's
unity-government offer, the Los Angeles earthquake, and the day's other
top stories. The finished page is stored beside this program as
front-page.png; this program copies it to the output directory the
grader reads, as entry.png. Only the Python standard library is used.
"""

import os
import shutil
import sys

IMAGE_NAME = "front-page.png"
OUTPUT_NAME = "entry.png"


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, IMAGE_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, OUTPUT_NAME)
    shutil.copyfile(source, target)
    size = os.path.getsize(target)
    with open(target, "rb") as handle:
        magic = handle.read(8)
    if magic != b"\x89PNG\r\n\x1a\n" or size == 0:
        print("error: %s is not a non-empty PNG file" % target)
        return 1
    print("Wrote %s (%d bytes)" % (target, size))
    return 0


if __name__ == "__main__":
    sys.exit(main())
