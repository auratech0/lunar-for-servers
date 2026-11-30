import os

BANFILE_PATH = os.environ.get("LUNAR_BANFILE", "config/BanFile.json")
DB_PATH = os.environ.get("LUNAR_DB", "data/server.db")
REVIEW_THRESHOLD = int(os.environ.get("LUNAR_THRESHOLD", "20"))
WINDOW_DAYS = int(os.environ.get("LUNAR_WINDOW_DAYS", "7"))
