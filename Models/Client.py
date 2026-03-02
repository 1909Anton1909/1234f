from Models.Base import *


class User(Base):
    id = PrimaryKeyField()
    login = CharField(max_length=100)
    password = CharField(max_length=20)
    role = BooleanField()


if __name__ == "__main__":
    connect().create_tables([User])