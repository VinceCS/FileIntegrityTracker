import os
def scan_directory(directory: str) -> list[str]:
    file_paths = []
    for root, dirs, files, in os.walk(directory):
        for file in files:
            full_path = os.path.join(root, file)
            file_paths.append(full_path)
    return file_paths