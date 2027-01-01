from pathlib import Path
from src.scanner import scan_directory

def test_scan_directory(tmp_path: Path) -> None:
    file1 = tmp_path / "file1.txt"
    file2 = tmp_path / "file2.txt"

    file1.write_text("Hello")
    file2.write_text("World")
    my_list = scan_directory(str(tmp_path))
    assert len(my_list) == 2
    assert str(file1) in my_list
    assert str(file2) in my_list

def test_recursive_scan(tmp_path: Path) -> None:
    subdirectory = tmp_path / "subfolder"
    subdirectory.mkdir()

    file1 = tmp_path / "file1.txt"
    file2 = subdirectory / "file2.txt"
    with open(file1, "w", encoding="utf-8") as file:
        file.write("hello world")
    with open(file2, "w", encoding="utf-8") as file:
        file.write("hello")
    my_list = scan_directory(tmp_path)

    assert len(my_list) == 2
    assert str(file1) in my_list
    assert str(file2) in my_list