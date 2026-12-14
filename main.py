#!/usr/bin/env python3
"""Write the entry image to /output/entry.png.

The picture: a tiny flour-dusted kitchen robot proudly hoisting a
hilariously lopsided sourdough loaf nearly as big as itself, one glowing
eye squinting with pride, flour handprints on its apron, warm kitchen
behind. The image ships in this repository as entry.jpg (JPEG bytes,
1024x1024, well under the 1 MiB gate); the program copies it verbatim
so every run is byte-identical.
"""

import os
import shutil


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "entry.jpg")
    os.makedirs("/output", exist_ok=True)
    # Verbatim copy: the gate accepts PNG or JPEG bytes at this path,
    # and identical bytes on every run keep the entry reproducible.
    shutil.copyfile(source, "/output/entry.png")


if __name__ == "__main__":
    main()
