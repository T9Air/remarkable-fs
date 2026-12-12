from remarkable_fs.connection import connect
from remarkable_fs.documents import DocumentRoot
import platform
import sys


def main(argv=None):
    if argv is None:
        argv = sys.argv

    if platform.system() != "Linux":
        raise RuntimeError("remarkable-fs is supported on Linux only")

    from remarkable_fs.fs import mount

    if len(argv) >= 2:
        mount_point = argv[1]
    else:
        mount_point = input("Directory: ")

    print("Connecting to reMarkable...")
    with connect(*argv[2:]) as conn:
        root = DocumentRoot(conn)
        print("Now serving documents at " + mount_point)
        mount(mount_point, root)
