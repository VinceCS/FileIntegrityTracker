import hashlib

def hash_file(file_path: str) -> str:
    with open(file_path, "rb") as file:
        hex_digest = hashlib.sha256(file.read()).hexdigest()
        return hex_digest