import argparse
from .core import BitFileCompressor, extract_7z

def main():
    parser = argparse.ArgumentParser(description="NinjaZipPy: Zip and Unzip .7z files")
    subparsers = parser.add_subparsers(dest="command", required=True)

    # zip command
    zip_parser = subparsers.add_parser("zip", help="Compress folder/files into .7z")
    zip_parser.add_argument("input", help="Path to file or folder")
    zip_parser.add_argument("output", help="Output .7z archive")

    # unzip command
    unzip_parser = subparsers.add_parser("unzip", help="Extract a .7z archive")
    unzip_parser.add_argument("input", help="Path to .7z file")
    unzip_parser.add_argument("output", help="Target folder for extraction")

    args = parser.parse_args()
    compressor = BitFileCompressor()

    if args.command == "zip":
        compressor.compress([args.input], args.output)
        print(f"✅ Compressed {args.input} → {args.output}")

    elif args.command == "unzip":
        extract_7z(args.input, args.output)
        print(f"✅ Extracted {args.input} → {args.output}")

if __name__ == "__main__":
    main()
