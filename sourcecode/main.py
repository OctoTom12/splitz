import tkinter as tk
import json
from pathlib import Path
import files_setup
import gui

#window running

app = gui.GUI()

app.create_widgets(files_setup.splits)

# Saveing Config
files_setup.save_config(files_setup.config)