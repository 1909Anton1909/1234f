from tkinter import ttk
from tkinter import *
from tkinter import messagebox
from Models.Users import *
from Controllers.UserController2 import *


class AuthApp(Tk):
    def __init__(self):
        super().__init__()

        # Основные настройки окна
        self.title("Авторизация")
        # размер окон
        self.geometry("400x500")
        self.resizable(False, False)

        self.current_user = None
        self.failed_attempts = 0

        auth = ttk.LabelFrame(self, text="")
        auth.pack(fill="x", padx=10, pady=5)
        # Поле для логина
        ttk.Label(auth, text="Логин:").grid(row=0, column=0, padx=5, pady=2, sticky="w")
        self.project_entry = ttk.Entry(auth)
        self.project_entry.grid(row=0, column=1, padx=5, pady=2, sticky="ew")

        # Поле для пароля
        ttk.Label(auth, text="Пароль:").grid(row=1, column=0, padx=5, pady=2, sticky="w")
        self.task_entry = ttk.Entry(auth)
        self.task_entry.grid(row=1, column=1, padx=5, pady=2, sticky="ew")

        ttk.Label(auth, text="Пароль:").grid(row=1, column=0, padx=5, pady=2, sticky="w")
        self.description_entry = ttk.Entry(auth)
        self.description_entry.grid(row=1, column=1, padx=5, pady=2, sticky="ew")

        self.auth_btn = ttk.Button(auth, text="Войти")
        self.auth_btn.grid(row=3, column=0, columnspan=2, pady=5)

        self.mainloop()


if __name__ == "__main__":
    app = AuthApp()
    app.mainloop()