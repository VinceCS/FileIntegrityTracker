# File Integrity Tracker

A Python-based cybersecurity tool that detects changes to
files within a directory using SHA-256 hashing and SQLite.

## Features

- Recursive directory scanning
- SHA-256 file hashing
- Persistent SQLite database storage
- Detection of added, modified, unchanged, and deleted files
- Automated unit testing with Pytest
- Continuous integration using GitHub Actions

## Technologies

- Python 3.10
- SQLite
- Pytest
- GitHub Actions

## Installation

```bash
git clone https://github.com/VinceCS/FileIntegrityTracker.git
cd FileIntegrityTracker
python -m pip install -r requirements.txt
```

## Usage

```bash
python src/main.py
```

Enter the directory path you want to monitor.

The application stores file hashes and compares them
against subsequent scans.

## Running Tests

```bash
python -m pytest -v
```

## Current Limitations

- Scans are initiated manually.
- Modified and deleted files remain flagged against
  their original baseline.
- Directory paths should be entered consistently.

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.