import os
from pathlib import Path
from typing import List, Dict, Union
import py7zr


class BitFileCompressor:
    """
    Handles compression of files and directories into .7z archives.
    """

    def __init__(self):
        # In original C++ this might store format info, features, etc.
        self.supports_multiple_files = True

    def _check_multiple_files(self, count: int):
        """
        Raises an exception if multiple files are given but format doesn't support it.
        """
        if count > 1 and not self.supports_multiple_files:
            raise ValueError("Cannot compress multiple files with this format")

    def compress(self, in_paths: Union[List[str], Dict[str, str]], out_file: str):
        """
        Compress a list of paths or a dictionary of {arcname: path} into a .7z archive.
        """
        if isinstance(in_paths, dict):
            self._check_multiple_files(len(in_paths))
        else:
            self._check_multiple_files(len(in_paths))

        with py7zr.SevenZipFile(out_file, "w") as archive:
            if isinstance(in_paths, dict):
                for arcname, path in in_paths.items():
                    archive.write(path, arcname)
            else:
                for path in in_paths:
                    path = Path(path)
                    if path.is_file():
                        archive.write(str(path), arcname=path.name)
                    elif path.is_dir():
                        archive.writeall(str(path), arcname=path.name)

    def compress_files(self, in_files: List[str], out_file: str):
        """
        Compress a list of files into a .7z archive.
        """
        self.compress(in_files, out_file)

    def compress_directory(self, in_dir: str, out_file: str, recursive: bool = True, filter_ext: str = None):
        """
        Compress an entire directory into a .7z archive.
        Optionally recursive, with optional file extension filter.
        """
        in_dir_path = Path(in_dir)
        files_to_add = []

        if recursive:
            iterator = in_dir_path.rglob("*")
        else:
            iterator = in_dir_path.glob("*")

        for f in iterator:
            if f.is_file() and (filter_ext is None or f.suffix == filter_ext):
                files_to_add.append(str(f))

        self.compress(files_to_add, out_file)


def extract_7z(archive_path: str, target_dir: str):
    """
    Extract a .7z archive to the target folder.
    """
    archive_path = os.path.abspath(archive_path)
    target_dir = os.path.abspath(target_dir)
    os.makedirs(target_dir, exist_ok=True)

    with py7zr.SevenZipFile(archive_path, "r") as archive:
        archive.extractall(path=target_dir)
