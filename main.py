#!/usr/bin/env python3
"""Copy the bundled front-page image to /output/entry.png.

Stdlib only: the grader runs with no network and no third-party
packages, so this program only reads the repo's entry.png, writes
it to the output path, and prints its sha256.
"""

import hashlib
import os
import shutil
import sys


# No network, no fonts, no third-party imports: the image is rendered
# ahead of time and shipped in this repo as entry.png.
def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    with open(src, "rb") as f:
        digest = hashlib.sha256(f.read()).hexdigest()
    shutil.copyfile(src, dst)
    print("entry.png sha256: " + digest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
