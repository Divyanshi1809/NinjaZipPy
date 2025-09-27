import argparse
import os
from .core import BitFileCompressor, extract_7z

def main():
    compressor = BitFileCompressor()

    parser = argparse.ArgumentParser(
        prog="ninjazip",
        description="NinjaZipPy - Zip/Unzip .7z archives"
    )
    sub = parser.add_subparsers(dest="command", required=True)

    # ZIP subcommand
    zip_parser = sub.add_parser("zip", help="Create a .7z archive")
    zip_parser.add_argument("source", help="File or folder to compress")
    zip_parser.add_argument(
        "archive",
        nargs="?",
        help="Output .7z file (default: source.7z)"
    )

    # UNZIP subcommand
    unzip_parser = sub.add_parser("unzip", help="Extract a .7z archive")
    unzip_parser.add_argument("archive", help=".7z file to extract")
    unzip_parser.add_argument(
        "target",
        nargs="?",
        default=".",
        help="Target folder (default: current)"
    )

    args = parser.parse_args()

    if args.command == "zip":
        source_path = args.source
        archive_path = args.archive or (os.path.abspath(source_path) + ".7z")

        # Check if source is a directory or file
        if os.path.isdir(source_path):
            compressor.compress_directory(source_path, archive_path)
        elif os.path.isfile(source_path):
            compressor.compress_files([source_path], archive_path)
        else:
            print(f"Error: {source_path} does not exist.")
            return

        print(f"Created archive: {archive_path}")

    elif args.command == "unzip":
        archive_path = args.archive
        target_path = args.target

        if not os.path.isfile(archive_path):
            print(f"Error: {archive_path} does not exist.")
            return

        extract_7z(archive_path, target_path)
        print(f"Extracted {archive_path} to {target_path}")

