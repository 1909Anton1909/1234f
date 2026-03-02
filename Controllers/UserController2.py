from Models.Users import *


class UsersController:

    @classmethod
    def registration(cls, login, password, role_id=1):
        """Регистрация нового пользователя"""
        try:
            # Проверяем, существует ли пользователь
            if Users.get_or_none(Users.login == login):
                return False, "Пользователь с таким логином уже существует"

            # Создаем пользователя
            Users.create(
                login=login,
                password=password,
                role_id=role_id,
                ban=0,
                failed_attempts=0
            )
            return True, "Пользователь успешно создан"
        except Exception as e:
            return False, f"Ошибка: {e}"

    @classmethod
    def auth(cls, login, password):
        """Авторизация пользователя"""
        # Ищем пользователя
        user = Users.get_or_none(Users.login == login)

        # Если пользователь не найден
        if not user:
            return {
                'success': False,
                'message': 'Вы ввели неверный логин или пароль'
            }

        # Проверяем, заблокирован ли
        if user.ban:
            return {
                'success': False,
                'message': 'Вы заблокированы. Обратитесь к администратору',
                'ban': True
            }

        # Проверяем пароль
        if user.password == password:
            # Сбрасываем счетчик попыток
            cls.reset_attempts(login)
            return {
                'success': True,
                'message': 'Вы успешно авторизовались',
                'user': user
            }
        else:
            # Увеличиваем счетчик неудачных попыток
            cls.add_failed_attempt(user)
            return {
                'success': False,
                'message': 'Вы ввели неверный логин или пароль'
            }

    @classmethod
    def add_failed_attempt(cls, user):
        """Увеличивает счетчик неудачных попыток"""
        attempts = (user.failed_attempts or 0) + 1
        Users.update({Users.failed_attempts: attempts}).where(Users.id == user.id).execute()

        # Блокируем после 3 неудачных попыток
        if attempts >= 3:
            Users.update({Users.ban: 1}).where(Users.id == user.id).execute()

    @classmethod
    def reset_attempts(cls, login):
        """Сбрасывает счетчик попыток"""
        user = Users.get_or_none(Users.login == login)
        if user:
            Users.update({Users.failed_attempts: 0}).where(Users.id == user.id).execute()

    @classmethod
    def unblock_user(cls, user_id):
        """Разблокировка пользователя"""
        Users.update({
            Users.ban: 0,
            Users.failed_attempts: 0
        }).where(Users.id == user_id).execute()

    @classmethod
    def get_all_users(cls):
        """Получить всех пользователей"""
        return Users.select()

    @classmethod
    def update_user(cls, user_id, **data):
        """Обновить данные пользователя"""
        Users.update(data).where(Users.id == user_id).execute()

    @classmethod
    def delete_user(cls, user_id):
        """Удалить пользователя"""
        Users.delete().where(Users.id == user_id).execute()

    @classmethod
    def is_admin(cls, user):
        """Проверка на админа (role_id=1)"""
        return user and user.role_id == 1


if __name__ == "__main__":
    # 1. ПРОВЕРКА РЕГИСТРАЦИИ
    print(UsersController.registration('testuser', '123123', 1))
    print(UsersController.registration('admin2', 'admin123', 2))

    # 2. ПРОВЕРКА АВТОРИЗАЦИИ
    # print(UsersController.auth('testuser', '123123'))
    # print(UsersController.auth('admin', 'wrongpass'))

    # 3. ПОЛУЧИТЬ ВСЕХ ПОЛЬЗОВАТЕЛЕЙ
    # users = UsersController.get_all_users()
    # for user in users:
    #     print(f"ID: {user.id}, Логин: {user.login}, Роль: {user.role_id}, Бан: {user.ban}")

    # 4. НАЙТИ ПОЛЬЗОВАТЕЛЯ ПО ЛОГИНУ
    # user = UsersController.get_user_by_login('admin')
    # if user:
    #     print(f"Найден: {user.login}, ID: {user.id}")

    # 5. РАЗБЛОКИРОВКА
    # UsersController.unblock_user(2)
    # print("Пользователь разблокирован")

    # 6. УДАЛЕНИЕ (осторожно!)
    # UsersController.delete_user(3)
    # print("Пользователь удален")

    # 7. ПРОВЕРКА НА АДМИНА
    # user = UsersController.get_user_by_login('admin')
    # if user:
    #     print(f"Является админом? {UsersController.is_admin(user)}")

    pass