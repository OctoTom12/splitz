import tkinter as tk
from tkinter import ttk

#Window Config

root = tk.Tk()
root.title("Splitz")
root.configure(bg="#000000")
root.resizable(False, False)

width = root.winfo_screenwidth()

root.geometry(f"{width}x50")

#Adding the widgets

widgets = []

def create_widgets(splits: dict):
    GamePickerLabel = tk.Label(root, text="Pick Game", bg="#000000", fg="#FFFFFF", font=("Arial", 16))
    GamePickerLabel.pack(side=tk.LEFT, padx=10)
    widgets.append(GamePickerLabel)

    GamePicker = ttk.Combobox(root, values=list(splits.keys()), state="readonly", font=("Arial", 16), foreground="#FFFFFF", background="#000000")
    GamePicker.pack(side=tk.LEFT, padx=10)
    GamePicker.bind("<<ComboboxSelected>>", lambda event: load_spliter(splits[GamePicker.get()], GamePicker.get()))
    widgets.append(GamePicker)

def load_spliter(splits: dict, selected_game: str):
    for widget in widgets:
        widget.destroy()

    widgets.clear()

    GameLabel = tk.Label(root, text=selected_game, bg="#000000", fg="#FFFFFF", font=("Arial", 16))
    GameLabel.pack(side=tk.LEFT, padx=10)
    widgets.append(GameLabel)
    
def mainloop():
    root.mainloop()