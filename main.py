#!/usr/bin/env python3
"""Sofa Fluff Denial: proud retriever, exploded cushion, zero remorse.

The cartoon is drawn in code by render.py (PIL, 2x supersample,
downscaled to 1024x1024, caption-free) and bundled beside this
program as entry.png. The grader runtime is bare python3.13 with no
PIL and no system fonts, so this entrypoint uses only the standard
library: it writes the bundled picture to /output/entry.png
(1024x1024, under the 1 MiB gate), where the make.fun gate and the
pairwise image judge read it.
"""
import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    src = os.path.join(here, "entry.png")
    if os.path.abspath(src) != os.path.abspath(dest):
        shutil.copyfile(src, dest)
    size = os.path.getsize(dest)
    assert 0 < size < 1048576, size
    print(f"wrote {dest}: {size / 1024:.1f} KiB")


if __name__ == "__main__":
    main()
