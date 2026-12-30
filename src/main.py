from textnode import *
import shutil, os, sys
from block_markdown import *

def main() -> None:

    try:
        clean_copy("static", "docs", False)
    except Exception as e:
        print(e)


def clean_copy(src, dst, deleted=True) -> None:
    if not os.path.exists(src):
        raise Exception(f"invalid path: {src}")
    if not deleted:
        if not os.path.exists(dst):
            os.mkdir(dst)
        elif os.path.isdir(dst):
            shutil.rmtree(dst)
            os.mkdir(dst)
        else:
            raise Exception(f"invalid path to directory: {dst}")
    if os.listdir(src) == os.listdir(dst):
        return
    for path in os.listdir(src):
        file_path = os.path.join(src, path)
        if os.path.isfile(file_path):
            shutil.copy(file_path, dst)
        else:
            dst_path = os.path.join(dst, path)
            os.mkdir(dst_path)
            clean_copy(file_path, dst_path)

main()
