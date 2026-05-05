
import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='maglev.proxy.rlwy.net',
        database='railway',
        user='root',
        password='eBxlEqlzzeCwJKhDygMEwNQMDdzZwrYw',
        port='33327'
    )

    if connection.is_connected():
        cursor = connection.cursor()

        query = '''CREATE TABLE noteTAD (
            id INTEGER NOT NULL PRIMARY KEY UNIQUE,
            nume TEXT,
            prenume TEXT,
            n1 INTEGER,
            n2 INTEGER
        );'''
        cursor.execute(query)
        print("Таблица создана успешно")

except Error as e:
    print("Ошибка подключения:", e)

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
        print("Соединение закрыто")