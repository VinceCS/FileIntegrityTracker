from src.hasher import hash_file

def test_hash_file(tmp_path):
    file = tmp_path / "sample.txt"
    file.write_bytes(b"hello")

    actual_value = hash_file(str(file))
    expected_value = "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"

    assert actual_value == expected_value