import tkinter as tk
import json
from pathlib import Path

#files 'n stuff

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

#window setup

root = tk.Tk()
root.title("Splitz")
root.configure(bg="#000000")
root.resizable(False, False)

width = root.winfo_screenwidth()

root.geometry(f"{width}x50")

root.mainloop()