import sqlite3

def initialize_database() -> None:
    con = sqlite3.connect("integrity.db")
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS files (
            file_path TEXT PRIMARY KEY,
            file_hash TEXT NOT NULL
        )
    """)

    con.commit()
    con.close()

def save_file_hash(file_path: str, file_hash: str) -> None:
    con = sqlite3.connect("integrity.db")
    cur = con.cursor() 
    cur.execute(
        "INSERT INTO files (file_path, file_hash) VALUES (?, ?)",
        (file_path, file_hash)
    )
    con.commit()
    con.close()

def get_file_hash(file_path: str,) -> str | None:
    con = sqlite3.connect("integrity.db")
    cur = con.cursor()
    cur.execute(
        "SELECT file_hash FROM files WHERE file_path = ?",
        (file_path, )
    )
    row = cur.fetchone()
    con.close()

    if row is None:
        return None
    else:
        return row[0]

def get_all_file_paths() -> list[str]:
    con = sqlite3.connect("integrity.db")
    cur = con.cursor()
    all_file_paths = []
    cur.execute(
        "SELECT file_path from files"
    )
    rows = cur.fetchall()
    for row in rows:
        all_file_paths.append(row[0])

    con.close()
    return all_file_paths