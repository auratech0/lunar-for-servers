import sqlite3
from . import config

PER_REPORTER_CAP = 1


def ranked_puids(db_path=config.DB_PATH, window_days=config.WINDOW_DAYS):
    conn = sqlite3.connect(db_path)
    try:
        rows = conn.execute(
            """SELECT reported_puid, reporter_puid, reported_at
               FROM reports WHERE reported_at > datetime('now', ?);""",
            (f"-{window_days} days",),
        ).fetchall()
    finally:
        conn.close()

    by_target = {}
    for target, reporter, when in rows:
        by_target.setdefault(target, {}).setdefault(reporter, []).append(when)

    results = []
    for target, reporters in by_target.items():
        score = 0.0
        for reporter, times in reporters.items():
            weight = min(len(times), PER_REPORTER_CAP)
            score += weight
        distinct = len(reporters)
        latest = max(max(times) for times in reporters.values())
        results.append({
            "puid": target,
            "score": round(score, 2),
            "distinct_reporters": distinct,
            "total_reports": sum(len(t) for t in reporters.values()),
            "latest": latest,
            "needs_review": distinct >= config.REVIEW_THRESHOLD,
        })
    results.sort(key=lambda r: (r["score"], r["latest"]), reverse=True)
    return results
