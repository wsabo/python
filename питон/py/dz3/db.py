import sqlite3

conn = sqlite3.connect("db1.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM users;")
rezultat = cursor.fetchall()

# Собираем список имён пользователей
lista_useri = []
for row in rezultat:
    lista_useri.append(row[1])

print(lista_useri)

account = input("Введите имя пользователя: ")

if account not in lista_useri:
    print("Ошибка: пользователь не найден")
else:
    password = input("Введите пароль: ")
    # Здесь можно добавить проверку пароля

conn.close()