import sys
sys.path.append(r'C:\Users\diana\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages')
import pandas as pd
data = {
    'Месяц': ['Январь', 'Февраль', 'Март', 'Апрель'],
    'Продажи': [1000, 1500, 1200, 1800]
}
df = pd.DataFrame(data)
df['Расходы']   = [500, 700, 600, 800]
print(df)   

df['Прибыль'] = df['Продажи'] - df['Расходы']
print(df)