from ninjazipy.core import create_7z, extract_7z
import os, tempfile, pathlib

def test_roundtrip(tmp_path: pathlib.Path):
    file = tmp_path / "hello.txt"
    file.write_text("hi")
    archive = tmp_path / "hello.7z"
    create_7z(str(file), str(archive))
    out = tmp_path / "out"
    extract_7z(str(archive), str(out))
    assert (out / "hello.txt").read_text() == "hi"
