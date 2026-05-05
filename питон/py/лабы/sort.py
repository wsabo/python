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
df['Город'] = ['Бухарест', 'Клуж', 'Тимишоара']

# Сортировка по зарплате
df_sorted = df.sort_values(by='Зарплата', ascending=False)
print(df_sorted)

# Группировка по возрасту и вычисление среднего значения зарплаты
grouped = df.groupby('Возраст')['Зарплата'].mean()
print(grouped)
