import json
from pathlib import Path

#Making files and folders for the app to run properly

app_sup = Path.home() / "Library" / "Application Support" / "talvarado.splitz"
splits_folder = app_sup / "splits"

splits_folder.mkdir(parents=True, exist_ok=True)

config_file = app_sup / "config.json"
config_file.touch(exist_ok=True)

# Load Splits

splits = {}

for f in splits_folder.glob("*.json"):
    with open(f, "r") as file:
        try:
            data = json.load(file)
            splits[data["Name"]] = data
        except json.JSONDecodeError:
            splits[f.stem] = {}

# Load config

with open(config_file, "r") as f:
    try:
        config = json.load(f)
    except json.JSONDecodeError:
        config = {}

def save_config(config):
    with open(config_file, "w") as f:
        json.dump(config, f, indent=4)