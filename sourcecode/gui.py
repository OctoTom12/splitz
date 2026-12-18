import tkinter as tk
from tkinter import ttk
import timer

#Window Class

class GUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Splitz")
        self.root.configure(bg="#000000")
        self.root.resizable(False, False)

        self.width = self.root.winfo_screenwidth()
        self.root.geometry(f"{self.width}x50")

        #Adding the widgets
        self.widgets = []

    def create_widgets(self, splits):
        self.GamePickerLabel = self.make_label("Select Game:")

        self.GamePicker = ttk.Combobox(self.root, values=list(splits.keys()))
        self.GamePicker.pack(side=tk.LEFT, padx=10)
        self.GamePicker.bind("<<ComboboxSelected>>", lambda event: self.update_category_picker(splits[self.GamePicker.get()]["Categories"]))
        self.widgets.append(self.GamePicker)

        self.CategoryPickerLabel = self.make_label("Select Category:")

        self.CategoryPicker = ttk.Combobox(self.root, values=[])
        self.CategoryPicker.pack(side=tk.LEFT, padx=10)
        self.CategoryPicker.bind("<<ComboboxSelected>>", lambda event: self.start_timer(self.GamePicker.get(), self.CategoryPicker.get()))
        self.widgets.append(self.CategoryPicker)

        self.mainloop()

    def make_label(self, text):
        label = tk.Label(self.root, text=text, bg="#000000", fg="#FFFFFF", font=("Helvetica", 20))
        label.pack(side=tk.LEFT, padx=10)
        self.widgets.append(label)
        return label

    def update_category_picker(self, categories):
        self.CategoryPicker['values'] = list(categories.keys())

    def start_timer(self, game, category):
        for widget in self.widgets:
            widget.destroy()
        
        self.game_label = self.make_label(game)
        self.category_label = self.make_label(category)

        self.timer_label = tk.Label(self.root, text="0.00", bg="#000000", fg="#FFFFFF", font=("Helvetica", 40))
        self.timer_label.place(x = self.width - 200, y=25, anchor="w")

        self.timer = timer.Timer()

        self.update_timer()

    def update_timer(self):
        self.timer.update()

        minutes_total, seconds = divmod(self.timer.elapsed_time, 60)
        hours, minutes = divmod(minutes_total, 60)

        if hours > 0:
            if minutes < 10:
                if seconds < 10:
                    self.time = f"{int(hours)}:0{int(minutes)}:0{round(seconds, 2)}"
                else:
                    self.time = f"{int(hours)}:0{int(minutes)}:{round(seconds, 2)}"
            else:
                if seconds < 10:
                    self.time = f"{int(hours)}:{int(minutes)}:0{round(seconds, 2)}"
                else:
                    self.time = f"{int(hours)}:{int(minutes)}:{round(seconds, 2)}"
        elif minutes > 0:
            if seconds < 10:
                self.time = f"{int(minutes)}:0{round(seconds, 2)}"
            else:
                self.time = f"{int(minutes)}:{round(seconds, 2)}"
        else:
            self.time = f"{round(seconds, 2)}"
        
        self.timer_label.config(text=self.time)

        self.root.after(16, self.update_timer)

    def mainloop(self):
        self.root.mainloop()