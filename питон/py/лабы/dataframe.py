import sys
sys.path.append(r'C:\Users\diana\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages')
import pandas as pd

# Создание DataFrame из словаря
data = {
    'Имя': ['Ана', 'Ион', 'Мария'],
    'Возраст': [28, 35, 22],
    'Зарплата': [3000, 4000, 2500]
}

df = pd.DataFrame(data)

# Печать DataFrame
print(df)
# Сортировка по зарплате
df_sorted = df.sort_values(by='Зарплата', ascending=False)
print(df_sorted)
# Группировка по возрасту и вычисление среднего значения зарплаты
grouped = df.groupby('Возраст')['Зарплата'].mean()
print(grouped)
# Добавление столбца с пропущенными значениями
df['Заполнено'] = [1, None, 3]

# Замена NaN на 0
df['Заполнено'].fillna(0, inplace=True)

# Проверка на наличие NaN
print(df.isnull().sum())
# Сохранение DataFrame в CSV файл
df.to_csv('data_employees.csv', index=False)
# Загрузка CSV файла в DataFrame
df_new = pd.read_csv('data_employees.csv')
print(df_new)




