import os
import shutil
import sys

from copystatic import copy_static
from gencontent import generate_pages_recursive


def main() -> None:
    source = "static"
    destination = "docs"

    basepath = sys.argv[1] if len(sys.argv) > 1 else "/"

    if not os.path.isdir(source):
        raise NotADirectoryError(f"Invalid source directory: {source}")

    if os.path.exists(destination):
        shutil.rmtree(destination)

    copy_static(source, destination)

    generate_pages_recursive("content", "template.html", destination, basepath)


if __name__ == "__main__":
    main()
