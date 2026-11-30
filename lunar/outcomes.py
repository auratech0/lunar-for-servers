import sqlite3
from datetime import datetime, timezone


def record_outcome(db_path, puid, decision, note=""):
    conn = sqlite3.connect(db_path)
    try:
        conn.execute(
            "CREATE TABLE IF NOT EXISTS lunar_outcomes (puid TEXT, decision TEXT, note TEXT, decided_at TEXT);")
        conn.execute(
            "INSERT INTO lunar_outcomes VALUES (?, ?, ?, ?);",
            (puid, decision, note, datetime.now(timezone.utc).isoformat()))
        conn.commit()
    finally:
        conn.close()
