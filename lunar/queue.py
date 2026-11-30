import sqlite3
from . import config


def ranked_puids(db_path=config.DB_PATH, window_days=config.WINDOW_DAYS):
    conn = sqlite3.connect(db_path)
    try:
        rows = conn.execute(
            """SELECT reported_puid, COUNT(*) AS n, COUNT(DISTINCT reporter_puid) AS reporters, MAX(reported_at) AS latest
               FROM reports WHERE reported_at > datetime('now', ?)
               GROUP BY reported_puid ORDER BY n DESC;""",
            (f"-{window_days} days",),
        ).fetchall()
    finally:
        conn.close()
    return [
        {"puid": puid, "reports": n, "reporters": reporters, "latest": latest,
         "needs_review": n >= config.REVIEW_THRESHOLD}
        for puid, n, reporters, latest in rows
    ]
