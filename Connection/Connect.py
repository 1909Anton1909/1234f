from peewee import *
#функция подключения к БД
def connect():
    mysql_db = MySQLDatabase('RobulA86_libery',
                             user='RobulA86',
                             password='RobulA86',
                             host='10.11.13.115',
                             port=3306)
    return mysql_db

if __name__ == "__main__":
    print(connect().connect())
