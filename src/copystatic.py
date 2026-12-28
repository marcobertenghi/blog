import os
import shutil


def copy_static(source: str, destination: str) -> None:
    if not os.path.exists(destination):
        os.mkdir(destination)

    contents = os.listdir(source)

    for content in contents:
        source_path = os.path.join(source, content)
        destination_path = os.path.join(destination, content)
        print(f"{source_path} -> {destination_path}")

        if os.path.isfile(source_path):
            shutil.copy(source_path, destination_path)
        elif os.path.isdir(source_path):
            copy_static(source_path, destination_path)
