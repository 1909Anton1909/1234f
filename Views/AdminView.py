from tkinter import ttk
from tkinter import *
from tkinter import messagebox
from Models.Users import *
from Controllers.UserController2 import UsersController


class AdminPanel(Tk):
    def __init__(self):
        super().__init__()

        # Основные настройки окна
        self.title("Административная панель")
        self.geometry("600x700")

        self.current_user = None

        # Сначала показываем авторизацию
        self.show_login()

    # ============== АВТОРИЗАЦИЯ ==============
    def show_login(self):
        """Форма авторизации"""
        for widget in self.winfo_children():
            widget.destroy()

        self.title("Авторизация")
        self.geometry("400x300")

        # Заголовок
        header = ttk.Label(self, text="Вход в систему", font=("Arial", 14))
        header.pack(pady=20)

        # Фрейм для входа
        login_frame = ttk.LabelFrame(self, text="Авторизация")
        login_frame.pack(fill="x", padx=50, pady=10)

        # Логин
        ttk.Label(login_frame, text="Логин:").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.login_entry = ttk.Entry(login_frame, width=20)
        self.login_entry.grid(row=0, column=1, padx=10, pady=10)

        # Пароль
        ttk.Label(login_frame, text="Пароль:").grid(row=1, column=0, padx=10, pady=10, sticky="w")
        self.password_entry = ttk.Entry(login_frame, width=20, show="*")
        self.password_entry.grid(row=1, column=1, padx=10, pady=10)

        # Кнопка входа
        self.login_btn = ttk.Button(login_frame, text="Войти", command=self.do_login)
        self.login_btn.grid(row=2, column=0, columnspan=2, pady=15)

        self.bind('<Return>', lambda e: self.do_login())

    def do_login(self):
        """Проверка авторизации"""
        login = self.login_entry.get().strip()
        password = self.password_entry.get()

        if not login or not password:
            messagebox.showerror("Ошибка", "Заполните все поля")
            return

        result = UsersController.auth(login, password)

        if result['success']:
            self.current_user = result['user']

            if UsersController.is_admin(self.current_user):
                messagebox.showinfo("Успех", "Добро пожаловать, администратор!")
                self.show_admin_panel()
            else:
                messagebox.showinfo("Успех", "Вы успешно авторизовались")
                self.show_user_panel()
        else:
            if result.get('ban'):
                messagebox.showerror("Блокировка", result['message'])
            else:
                messagebox.showerror("Ошибка", result['message'])

    # ============== ПАНЕЛЬ ПОЛЬЗОВАТЕЛЯ ==============
    def show_user_panel(self):
        """Панель обычного пользователя"""
        for widget in self.winfo_children():
            widget.destroy()

        self.title("Пользователь")
        self.geometry("400x300")

        # Приветствие
        frame = ttk.LabelFrame(self, text="Добро пожаловать")
        frame.pack(fill="x", padx=50, pady=50)

        ttk.Label(frame, text=f"Вы вошли как: {self.current_user.login}",
                  font=("Arial", 12)).pack(pady=20)
        ttk.Label(frame, text="Роль: Пользователь").pack(pady=5)

        ttk.Button(self, text="Выйти", command=self.show_login).pack(pady=20)

    # ============== ПАНЕЛЬ АДМИНИСТРАТОРА (ВСЕ В ОДНОМ ОКНЕ) ==============
    def show_admin_panel(self):
        """Панель администратора - весь функционал в одном окне"""
        for widget in self.winfo_children():
            widget.destroy()

        self.title("Административная панель")
        self.geometry("650x750")

        # Заголовок
        header = ttk.Label(self, text=f"Панель администратора - {self.current_user.login}",
                           font=("Arial", 14))
        header.pack(pady=10)

        # ========== 1. ДОБАВЛЕНИЕ ПОЛЬЗОВАТЕЛЯ ==========
        add_frame = ttk.LabelFrame(self, text="Добавить нового пользователя")
        add_frame.pack(fill="x", padx=10, pady=5)

        # Логин
        ttk.Label(add_frame, text="Логин:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.add_login = ttk.Entry(add_frame, width=20)
        self.add_login.grid(row=0, column=1, padx=5, pady=5)

        # Пароль
        ttk.Label(add_frame, text="Пароль:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.add_password = ttk.Entry(add_frame, width=20, show="*")
        self.add_password.grid(row=1, column=1, padx=5, pady=5)

        # Роль
        ttk.Label(add_frame, text="Роль:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.add_role = StringVar(value="2")
        ttk.Radiobutton(add_frame, text="Пользователь", variable=self.add_role,
                        value="2").grid(row=2, column=1, sticky="w")
        ttk.Radiobutton(add_frame, text="Администратор", variable=self.add_role,
                        value="1").grid(row=3, column=1, sticky="w")

        # Кнопка добавления
        self.add_btn = ttk.Button(add_frame, text="Добавить пользователя", command=self.add_user)
        self.add_btn.grid(row=4, column=0, columnspan=2, pady=10)

        # ========== 2. РЕДАКТИРОВАНИЕ ПОЛЬЗОВАТЕЛЯ ==========
        edit_frame = ttk.LabelFrame(self, text="Редактировать пользователя")
        edit_frame.pack(fill="x", padx=10, pady=5)

        # ID для редактирования
        ttk.Label(edit_frame, text="ID пользователя:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.edit_id = ttk.Entry(edit_frame, width=10)
        self.edit_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        # Кнопка загрузить данные
        self.load_btn = ttk.Button(edit_frame, text="Загрузить данные", command=self.load_user_data)
        self.load_btn.grid(row=0, column=2, padx=5, pady=5)

        # Новый логин
        ttk.Label(edit_frame, text="Новый логин:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
        self.edit_login = ttk.Entry(edit_frame, width=20)
        self.edit_login.grid(row=1, column=1, padx=5, pady=5)

        # Новый пароль
        ttk.Label(edit_frame, text="Новый пароль:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
        self.edit_password = ttk.Entry(edit_frame, width=20, show="*")
        self.edit_password.grid(row=2, column=1, padx=5, pady=5)

        # Новая роль
        ttk.Label(edit_frame, text="Новая роль:").grid(row=3, column=0, padx=5, pady=5, sticky="w")
        self.edit_role = StringVar(value="2")
        ttk.Radiobutton(edit_frame, text="Пользователь", variable=self.edit_role,
                        value="2").grid(row=3, column=1, sticky="w")
        ttk.Radiobutton(edit_frame, text="Администратор", variable=self.edit_role,
                        value="1").grid(row=4, column=1, sticky="w")

        # Статус бана
        self.edit_ban = IntVar(value=0)
        ttk.Checkbutton(edit_frame, text="Заблокирован", variable=self.edit_ban).grid(
            row=5, column=0, columnspan=2, pady=5)

        # Кнопка обновления
        self.update_btn = ttk.Button(edit_frame, text="Обновить данные", command=self.update_user)
        self.update_btn.grid(row=6, column=0, columnspan=2, pady=10)

        # ========== 3. УДАЛЕНИЕ ПОЛЬЗОВАТЕЛЯ ==========
        delete_frame = ttk.LabelFrame(self, text="Удалить пользователя")
        delete_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(delete_frame, text="ID пользователя:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.delete_id = ttk.Entry(delete_frame, width=10)
        self.delete_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        self.delete_btn = ttk.Button(delete_frame, text="Удалить", command=self.delete_user)
        self.delete_btn.grid(row=1, column=0, columnspan=2, pady=5)

        # ========== 4. РАЗБЛОКИРОВКА ==========
        unblock_frame = ttk.LabelFrame(self, text="Разблокировать пользователя")
        unblock_frame.pack(fill="x", padx=10, pady=5)

        ttk.Label(unblock_frame, text="ID пользователя:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
        self.unblock_id = ttk.Entry(unblock_frame, width=10)
        self.unblock_id.grid(row=0, column=1, padx=5, pady=5, sticky="w")

        self.unblock_btn = ttk.Button(unblock_frame, text="Разблокировать", command=self.unblock_user)
        self.unblock_btn.grid(row=1, column=0, columnspan=2, pady=5)

        # ========== 5. СПИСОК ПОЛЬЗОВАТЕЛЕЙ ==========
        list_frame = ttk.LabelFrame(self, text="Все пользователи")
        list_frame.pack(fill="both", expand=True, padx=10, pady=5)

        # Текстовое поле для списка
        self.user_text = Text(list_frame, height=8, width=70)
        self.user_text.pack(fill="both", expand=True, padx=5, pady=5)

        # Кнопка обновления списка
        self.refresh_btn = ttk.Button(list_frame, text="Обновить список", command=self.refresh_list)
        self.refresh_btn.pack(pady=5)

        # Кнопка выхода
        self.logout_btn = ttk.Button(self, text="Выйти", command=self.show_login)
        self.logout_btn.pack(pady=10)

        # Загружаем список при открытии
        self.refresh_list()

    # ============== ФУНКЦИИ ДЛЯ РАБОТЫ С ПОЛЬЗОВАТЕЛЯМИ ==============

    def refresh_list(self):
        """Обновление списка пользователей"""
        self.user_text.delete(1.0, END)

        users = UsersController.get_all_users()

        # Заголовок
        self.user_text.insert(END, f"{'ID':<5} {'Логин':<15} {'Роль':<12} {'Статус':<10} {'Попытки':<8}\n")
        self.user_text.insert(END, "-" * 60 + "\n")

        # Данные
        for user in users:
            role = "Админ" if user.role_id == 1 else "Пользователь"
            status = "ЗАБЛОКИРОВАН" if user.ban else "активен"
            attempts = user.failed_attempts or 0
            self.user_text.insert(END, f"{user.id:<5} {user.login:<15} {role:<12} {status:<10} {attempts:<8}\n")

    def add_user(self):
        """Добавление пользователя"""
        login = self.add_login.get().strip()
        password = self.add_password.get()
        role_id = int(self.add_role.get())

        if not login or not password:
            messagebox.showerror("Ошибка", "Заполните все поля")
            return

        result, msg = UsersController.registration(login, password, role_id)

        if result:
            messagebox.showinfo("Успех", msg)
            self.add_login.delete(0, END)
            self.add_password.delete(0, END)
            self.refresh_list()
        else:
            messagebox.showerror("Ошибка", msg)

    def load_user_data(self):
        """Загрузка данных пользователя для редактирования"""
        try:
            user_id = int(self.edit_id.get())
        except:
            messagebox.showerror("Ошибка", "Введите корректный ID")
            return

        user = UsersController.get_user_by_id(user_id)

        if user:
            self.edit_login.delete(0, END)
            self.edit_login.insert(0, user.login)

            self.edit_password.delete(0, END)

            self.edit_role.set("1" if user.role_id == 1 else "2")
            self.edit_ban.set(1 if user.ban else 0)

            messagebox.showinfo("Успех", f"Данные пользователя {user.login} загружены")
        else:
            messagebox.showerror("Ошибка", "Пользователь не найден")

    def update_user(self):
        """Обновление данных пользователя"""
        try:
            user_id = int(self.edit_id.get())
        except:
            messagebox.showerror("Ошибка", "Введите корректный ID")
            return

        login = self.edit_login.get().strip()
        password = self.edit_password.get()
        role_id = int(self.edit_role.get())
        ban = self.edit_ban.get()

        if not login or not password:
            messagebox.showerror("Ошибка", "Заполните все поля")
            return

        data = {
            'login': login,
            'password': password,
            'role_id': role_id,
            'ban': ban
        }

        UsersController.update_user(user_id, **data)
        messagebox.showinfo("Успех", "Данные пользователя обновлены")
        self.refresh_list()

    def delete_user(self):
        """Удаление пользователя"""
        try:
            user_id = int(self.delete_id.get())
        except:
            messagebox.showerror("Ошибка", "Введите корректный ID")
            return

        user = UsersController.get_user_by_id(user_id)

        if not user:
            messagebox.showerror("Ошибка", "Пользователь не найден")
            return

        if user.login == "admin":
            messagebox.showerror("Ошибка", "Нельзя удалить администратора")
            return

        result = messagebox.askyesno("Подтверждение", f"Удалить пользователя {user.login}?")
        if result:
            UsersController.delete_user(user_id)
            messagebox.showinfo("Успех", "Пользователь удален")
            self.delete_id.delete(0, END)
            self.refresh_list()

    def unblock_user(self):
        """Разблокировка пользователя"""
        try:
            user_id = int(self.unblock_id.get())
        except:
            messagebox.showerror("Ошибка", "Введите корректный ID")
            return

        user = UsersController.get_user_by_id(user_id)

        if not user:
            messagebox.showerror("Ошибка", "Пользователь не найден")
            return

        UsersController.unblock_user(user_id)
        messagebox.showinfo("Успех", f"Пользователь {user.login} разблокирован")
        self.unblock_id.delete(0, END)
        self.refresh_list()


if __name__ == "__main__":
    app = AdminPanel()
    app.mainloop()