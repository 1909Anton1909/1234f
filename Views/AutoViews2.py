from tkinter import ttk
from tkinter import *
from Models.Users import *
from Controllers.UserController2 import *


class AuthApp(Tk):
    def __init__(self):
        super().__init__()

        # Основные настройки окна
        self.title("Авторизация")
        self.geometry("400x500")
        self.resizable(False, False)

        self.current_user = None
        self.failed_attempts = 0




        # Заголовок
        header = ttk.Label(self, text="Авторизация")
        header.pack(pady=20)

        # Фрейм для формы входа
        login_frame = ttk.LabelFrame(self, text="Вход в систему")
        login_frame.pack(fill="x", padx=40, pady=10)

        # Логин
        ttk.Label(login_frame, text="Логин:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.login_entry = ttk.Entry(login_frame, width=30)
        self.login_entry.grid(row=0, column=1, padx=10, pady=10)

        # Пароль
        ttk.Label(login_frame, text="Пароль:").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.password_entry = ttk.Entry(login_frame, width=30, show="*")
        self.password_entry.grid(row=1, column=1, padx=10, pady=10)

        # Кнопка входа
        self.login_btn = ttk.Button(login_frame, text="Войти")
        self.login_btn.grid(row=2, column=0, columnspan=2, pady=15)

if __name__ == "__main__":
    app = AuthApp()
    app.mainloop()