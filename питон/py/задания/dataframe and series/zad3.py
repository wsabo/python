import sys
sys.path.append(r'C:\Users\diana\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages')
import pandas as pd

data = {
    'Продукт': ['Ноутбук', 'Телефон', 'Планшет', 'Телевизор'],
    'Цена': [2500, 1200, 800, 2200],
    'Запас': [10, 30, 20, 5]
}
df = pd.DataFrame(data)
sdf = df[df['Цена'] > 1500]
print(sdf)
mdf = df['Цена'].mean()
print(mdf)
sortdf= df.sort_values(by='Цена', ascending=False)
print(sortdf)