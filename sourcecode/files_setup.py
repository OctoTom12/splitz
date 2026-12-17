import json
from pathlib import Path

app_sup = Path.home() / "Library" / "Application Support" / "talvarado.splitz"
splits_folder = app_sup / "splits"

splits_folder.mkdir(parents=True, exist_ok=True)

config_file = app_sup / "config.json"
config_file.touch(exist_ok=True)

with open(config_file, "r") as f:
    try:
        config = json.load(f)
    except json.JSONDecodeError:
        config = {}

def save_config(config):
    with open(config_file, "w") as f:
        json.dump(config, f, indent=4)