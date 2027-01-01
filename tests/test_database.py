from pathlib import Path
from src.database import (
    initialize_database,
    save_file_hash,
    get_file_hash,
    get_all_file_paths
)
def test_initialize_database(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    initialize_database()
    database_path = tmp_path / "integrity.db"
    assert database_path.exists()

def test_save_and_get_file_hash(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    initialize_database()

    file_path = "example.txt"
    file_hash = "abc123"
    save_file_hash(file_path, file_hash)
    assert file_hash == get_file_hash(file_path)

def test_get_nonexistent_file_hash(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    initialize_database()
    file_path = "nonexistent.txt"
    assert get_file_hash(file_path) == None

def test_get_all_file_paths(tmp_path: Path, monkeypatch) -> None:
    monkeypatch.chdir(tmp_path)
    initialize_database()
    file_path = "a.txt"
    file2_path = "b.txt"
    save_file_hash(file_path, "abc123")
    save_file_hash(file2_path, "xyz456")

    stored_paths = get_all_file_paths()

    assert len(stored_paths) == 2
    assert file_path in stored_paths
    assert file2_path in stored_paths