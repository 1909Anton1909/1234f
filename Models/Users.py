from Models.Base import *


class Users(Base):
    id = PrimaryKeyField()
    login = CharField(max_length=100)
    password = CharField(max_length=20)
    role_id = IntegerField()
    ban = BooleanField()
    failed_attempts = IntegerField()



if __name__ == "__main__":
    connect().create_tables([Users])