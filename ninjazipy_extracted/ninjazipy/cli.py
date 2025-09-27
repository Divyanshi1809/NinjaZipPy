import argparse
import os
from .core import create_7z, extract_7z

def main():
    parser = argparse.ArgumentParser(prog="ninjazip", description="Zip/Unzip .7z archives")
    sub = parser.add_subparsers(dest="command", required=True)

    z = sub.add_parser("zip", help="Create a .7z archive")
    z.add_argument("source", help="File or folder to compress")
    z.add_argument("archive", nargs="?", help="Output .7z file (default: source.7z)")

    u = sub.add_parser("unzip", help="Extract a .7z archive")
    u.add_argument("archive", help=".7z file to extract")
    u.add_argument("target", nargs="?", default=".", help="Target folder (default: current)")

    args = parser.parse_args()

    if args.command == "zip":
        output = args.archive or (os.path.abspath(args.source) + ".7z")
        create_7z(args.source, output)
        print(f"Created {output}")
    elif args.command == "unzip":
        extract_7z(args.archive, args.target)
        print(f"Extracted to {args.target}")
