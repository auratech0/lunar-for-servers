import sqlite3
from lunar.queue import ranked_puids


def make_db(tmp_path, rows):
    db = tmp_path / "t.db"
    conn = sqlite3.connect(db)
    conn.execute("CREATE TABLE reports (reported_puid TEXT, reporter_puid TEXT, reported_at TEXT);")
    conn.executemany("INSERT INTO reports VALUES (?, ?, datetime('now'));", rows)
    conn.commit()
    conn.close()
    return str(db)


def test_one_reporter_spam_counts_once(tmp_path):
    db = make_db(tmp_path, [("A", "r1")] * 10)
    res = ranked_puids(db)
    assert res[0]["score"] == 1
    assert res[0]["distinct_reporters"] == 1


def test_distinct_reporters_count(tmp_path):
    db = make_db(tmp_path, [("A", f"r{i}") for i in range(5)])
    res = ranked_puids(db)
    assert res[0]["distinct_reporters"] == 5
    assert res[0]["score"] == 5
