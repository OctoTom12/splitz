import tkinter as tk
import json
from pathlib import Path
import files_setup
import gui

#window running

gui.create_widgets(files_setup.splits)

gui.mainloop()

# Saveing Config
files_setup.save_config(files_setup.config)