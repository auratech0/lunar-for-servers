from lunar.queue import ranked_puids


def test_ranked_puids_returns_list(tmp_path):
    import sqlite3
    db = tmp_path / "t.db"
    conn = sqlite3.connect(db)
    conn.execute("CREATE TABLE reports (reported_puid TEXT, reporter_puid TEXT, reported_at TEXT);")
    conn.commit()
    conn.close()
    assert ranked_puids(str(db)) == []
