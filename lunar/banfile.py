import json
from . import config


def load_review_list(path=config.BANFILE_PATH):
    try:
        with open(path) as f:
            data = json.load(f)
    except FileNotFoundError:
        return set()
    return {entry["puid"] for entry in data.get("entries", []) if "puid" in entry}
