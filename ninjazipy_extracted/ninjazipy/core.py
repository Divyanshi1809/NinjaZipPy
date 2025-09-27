import os
import py7zr

def create_7z(source_path: str, archive_path: str):
    """Compress a file or folder into a .7z archive."""
    source_path = os.path.abspath(source_path)
    archive_path = os.path.abspath(archive_path)
    os.makedirs(os.path.dirname(archive_path) or ".", exist_ok=True)
    with py7zr.SevenZipFile(archive_path, "w") as archive:
        if os.path.isdir(source_path):
            archive.writeall(source_path, arcname=os.path.basename(source_path))
        else:
            archive.write(source_path, arcname=os.path.basename(source_path))

def extract_7z(archive_path: str, target_dir: str):
    """Extract a .7z archive to the target folder."""
    archive_path = os.path.abspath(archive_path)
    target_dir = os.path.abspath(target_dir)
    os.makedirs(target_dir, exist_ok=True)
    with py7zr.SevenZipFile(archive_path, "r") as archive:
        archive.extractall(path=target_dir)
