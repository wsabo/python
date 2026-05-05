import sys
sys.path.append(r'C:\Users\diana\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages')
import pandas as pd
import numpy as np

# Устанавливаем количество строк
n_rows = 10

# Создаем словарь со случайными данными
data = {
    'ID': range(101, 101 + n_rows),
    'Товар': ['Смартфон', 'Ноутбук', 'Монитор', 'Мышь', 'Клавиатура', 
              'Принтер', 'Сканер', 'Наушники', 'Колонки', 'Роутер'],
    'Количество': np.random.randint(1, 50, size=n_rows),
    'Цена': np.random.uniform(50.0, 1000.0, size=n_rows).round(2),
    'В наличии': [True, True, False, True, False, True, True, False, True, True]
}

# Создаем DataFrame
df = pd.DataFrame(data)

# Искусственно добавляем пропуски (NaN) для проверки fillna
df.loc[2, 'Цена'] = np.nan
df.loc[5, 'Количество'] = np.nan

# Сохраняем в CSV
df.to_csv('sales_data.csv', index=False, encoding='utf-8-sig')

print("Файл 'sales_data.csv' успешно создан!")
print(df.head())