import sys
sys.path.append(r'C:\Users\diana\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages')
import pandas as pd

data = {
    'Имя': ['Алекс', 'Мария', 'Иоанн', 'Елена'],
    'Отдел': ['IT', 'HR', 'IT', 'Маркетинг'],
    'Зарплата': [3000, 2500, 3500, 2800],
    'Опыт': [5, 2, 7, 4]
}
df = pd.DataFrame(data)
fdf = df[df['Отдел'] == 'IT']
print(fdf)
print(df['Зарплата'].mean())
sorted_df = df[df['Опыт'] > 4.9]
print(sorted_df)