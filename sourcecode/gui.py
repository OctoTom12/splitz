import tkinter as tk

root = tk.Tk()
root.title("Splitz")
root.configure(bg="#000000")
root.resizable(False, False)

width = root.winfo_screenwidth()

root.geometry(f"{width}x50")

def mainloop():
    root.mainloop()