import sys
sys.path.append(r'C:\Users\diana\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages')
import pandas as pd
data = {
    'Имя': ['Ана', 'Ион', 'Мария'],
    'Возраст': [28, 35, 22],
    'Зарплата': [3000, 4000, 2500]
}
df = pd.DataFrame(data)

df['Город'] = ['Бухарест', 'Клуж', 'Тимишоара']
print(df)

df.at[1, 'Зарплата'] = 4500
print(df)