import tkinter as tk
from tkinter import messagebox, simpledialog, ttk
import pickle
import os

DATA_FILE = "boardgames.dat"

class BoardGameApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Коллекция настольных игр")
        self.games = []

        self.load_data()
        self.create_widgets()
        self.populate_table()

    def create_widgets(self):
        frame = tk.Frame(self.root)
        frame.pack(padx=10, pady=10)

        tk.Button(frame, text="Добавить", command=self.add_game).grid(row=0, column=0, padx=5)
        tk.Button(frame, text="Редактировать", command=self.edit_game).grid(row=0, column=1, padx=5)
        tk.Button(frame, text="Удалить", command=self.delete_game).grid(row=0, column=2, padx=5)
        tk.Button(frame, text="Сохранить", command=self.save_data).grid(row=0, column=3, padx=5)

        columns = ("title", "publisher", "year", "genre", "players", "expansions")
        self.tree = ttk.Treeview(frame, columns=columns, show="headings", height=10)
        self.tree.grid(row=1, column=0, columnspan=4, pady=10)

        headers = ["Название", "Издатель", "Год", "Жанр", "Игроков", "Дополнения"]
        for col, header in zip(columns, headers):
            self.tree.heading(col, text=header)

    def populate_table(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for g in self.games:
            self.tree.insert("", "end", values=(
                g["title"], g["publisher"], g["year"], g["genre"],
                g["players"], "Да" if g["expansions"] else "Нет"
            ))

    def add_game(self):
        data = self.get_game_input()
        if data:
            self.games.append(data)
            self.populate_table()

    def edit_game(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Выбор", "Выберите игру для редактирования.")
            return
        index = self.tree.index(selected[0])
        data = self.get_game_input(self.games[index])
        if data:
            self.games[index] = data
            self.populate_table()

    def delete_game(self):
        selected = self.tree.selection()
        if not selected:
            messagebox.showwarning("Выбор", "Выберите игру для удаления.")
            return
        index = self.tree.index(selected[0])
        del self.games[index]
        self.populate_table()

    def get_game_input(self, default=None):
        dialog = tk.Toplevel(self.root)
        dialog.title("Добавить / Редактировать игру")
        dialog.grab_set()

        fields = {
            "Название": tk.StringVar(value=default["title"] if default else ""),
            "Издатель": tk.StringVar(value=default["publisher"] if default else ""),
            "Год выпуска": tk.StringVar(value=default["year"] if default else ""),
            "Жанр": tk.StringVar(value=default["genre"] if default else ""),
            "Количество игроков": tk.StringVar(value=str(default["players"]) if default else "2"),
            "Есть дополнения": tk.BooleanVar(value=default["expansions"] if default else False)
        }

        for i, (label, var) in enumerate(fields.items()):
            tk.Label(dialog, text=label).grid(row=i, column=0, sticky="e", pady=2)
            if isinstance(var, tk.BooleanVar):
                tk.Checkbutton(dialog, variable=var).grid(row=i, column=1, sticky="w")
            else:
                tk.Entry(dialog, textvariable=var).grid(row=i, column=1)

        result = {}

        def on_submit():
            try:
                year = int(fields["Год выпуска"].get())
            except ValueError:
                messagebox.showerror("Ошибка", "Год выпуска должен быть числом.")
                return

            try:
                players = int(fields["Количество игроков"].get())
            except ValueError:
                messagebox.showerror("Ошибка", "Количество игроков должно быть числом.")
                return

            result.update({
                "title": fields["Название"].get(),
                "publisher": fields["Издатель"].get(),
                "year": year,
                "genre": fields["Жанр"].get(),
                "players": players,
                "expansions": fields["Есть дополнения"].get()
            })
            dialog.destroy()

        tk.Button(dialog, text="OK", command=on_submit).grid(row=len(fields), column=0, columnspan=2, pady=10)

        self.root.wait_window(dialog)
        return result if result else None

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "rb") as f:
                self.games = pickle.load(f)

    def save_data(self):
        with open(DATA_FILE, "wb") as f:
            pickle.dump(self.games, f)
        messagebox.showinfo("Сохранено", "Данные сохранены.")

root = tk.Tk()
BoardGameApp(root)
root.mainloop()
