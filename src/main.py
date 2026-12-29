import os
import shutil

from copystatic import copy_static
from gencontent import generate_pages_recursive


def main() -> None:
    source = "static"
    destination = "public"

    if not os.path.isdir(source):
        raise NotADirectoryError(f"Invalid source directory: {source}")

    if os.path.exists(destination):
        shutil.rmtree(destination)

    copy_static(source, destination)

    generate_pages_recursive("content", "template.html", destination)


if __name__ == "__main__":
    main()
