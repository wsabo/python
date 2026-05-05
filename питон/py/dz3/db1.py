import sqlite3

conn = sqlite3.connect("db1.db")   # подключаемся к файлу БД
cursor = conn.cursor()

cursor.execute("SELECT * FROM users;")   # выполняем запрос
rezultat = cursor.fetchall()             # получаем все строки

conn.close()   # закрываем соединение
print(rezultat)