"""Cutest Kitten Picture Showdown — entry program.

Writes one AI-generated kitten picture to ``<OUTPUT_DIR>/entry.png``.

The picture is shipped in this repository as ``kitten.png`` (a 1024x1024
PNG, under the 1 MiB gate limit) and is copied verbatim to the output
location. The program is fully deterministic, uses only the Python
standard library, and needs no network access at grading time.
"""

import os
import shutil
import sys

ASSET = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kitten.png")
OUTPUT_NAME = "entry.png"


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, OUTPUT_NAME)
    shutil.copyfile(ASSET, destination)
    size = os.path.getsize(destination)
    print(f"Wrote {destination} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
