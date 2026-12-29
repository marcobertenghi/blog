import argparse
import shutil
from pathlib import Path
from tempfile import TemporaryDirectory

from copystatic import copy_static
from gencontent import generate_site


def main() -> None:
    parser = argparse.ArgumentParser(description="Build the blog.")
    parser.add_argument("basepath", nargs="?", default="/")
    parser.add_argument(
        "--preview", action="store_true", help="Write to .preview instead of docs"
    )
    args = parser.parse_args()
    basepath = "/" + args.basepath.strip("/")
    if basepath != "/":
        basepath += "/"
    destination = Path(".preview" if args.preview else "docs")

    # A malformed draft should leave the last successful build intact.
    with TemporaryDirectory(dir=".") as temporary:
        output = Path(temporary)
        copy_static("static", temporary)
        generate_site(Path("content"), output, basepath)
        if destination.exists():
            shutil.rmtree(destination)
        output.rename(destination)
    print(f"Built {destination} for {basepath}")


if __name__ == "__main__":
    main()
