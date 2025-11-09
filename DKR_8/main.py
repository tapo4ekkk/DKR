import tkinter as tk
from tkinter import ttk

class StopwatchApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Секундомер")

        self.running = False
        self.time = 0  # время в секундах

        self.label = ttk.Label(root, text="00:00:00", font=("Helvetica", 48))
        self.label.pack(pady=20)

        self.start_button = ttk.Button(root, text="Старт", command=self.start)
        self.start_button.pack(side="left", padx=10, pady=10)

        self.pause_button = ttk.Button(root, text="Пауза", command=self.pause)
        self.pause_button.pack(side="left", padx=10, pady=10)

        self.reset_button = ttk.Button(root, text="Сброс", command=self.reset)
        self.reset_button.pack(side="left", padx=10, pady=10)

    def update(self):
        if self.running:
            self.time += 1
            self.label.config(text=self.format_time(self.time))
            self.root.after(1000, self.update)

    def format_time(self, seconds):
        hrs = seconds // 3600
        mins = (seconds % 3600) // 60
        secs = seconds % 60
        return f"{hrs:02}:{mins:02}:{secs:02}"

    def start(self):
        if not self.running:
            self.running = True
            self.update()

    def pause(self):
        self.running = False

    def reset(self):
        self.running = False
        self.time = 0
        self.label.config(text="00:00:00")

if __name__ == "__main__":
    root = tk.Tk()
    app = StopwatchApp(root)
    root.mainloop()
