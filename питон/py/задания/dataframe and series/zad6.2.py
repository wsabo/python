import sys
sys.path.append(r'C:\Users\diana\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages')
import pandas as pd

# Загрузка данных из CSV-файла
df = pd.read_csv('sales_data.csv')

# 1. Какие типы данных присутствуют в столбцах DataFrame?
# Метод dtypes возвращает типы данных для каждого столбца
print("Типы данных в столбцах:")
print(df.dtypes)

# 2. Найдите максимальное значение в числовом столбце.
# Предположим, что в файле есть столбец 'Выручка' (или 'Sales')
# Мы выбираем только числовые столбцы и находим максимум
numeric_df = df.select_dtypes(include=['number'])
if not numeric_df.empty:
    max_values = numeric_df.max()
    print("\nМаксимальные значения в числовых столбцах:")
    print(max_values)
else:
    print("\nЧисловые столбцы не найдены.")

# 3. Замените все значения NaN на 0.
# Метод fillna(0) заменяет все пропуски на указанное значение
df_filled = df.fillna(0)

# Проверка результата (вывод первых строк)
print("\nПервые 5 строк после замены NaN на 0:")
print(df_filled.head())