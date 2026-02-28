import json
from pathlib import Path

CONFIG_FILE = Path("config.json")


def save_config(data):
    with open(CONFIG_FILE, "w") as f:
        json.dump(data, f)


def load_config():
    if CONFIG_FILE.exists():
        return json.load(open(CONFIG_FILE))
    return {}