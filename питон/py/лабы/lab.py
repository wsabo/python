import sys
sys.path.append(r'C:\Users\diana\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages')
import pandas as pd

# Создание Series
data = [10, 20, 30, 40, 50]
series = pd.Series(data)

# Печать Series
print(series)

index = ['a', 'b', 'c', 'd', 'e']
series_with_index = pd.Series(data, index=index)

# Печать Series
print(series_with_index)
# Доступ к значению с индексом 'c'
print(series_with_index['c'])

# Доступ к первым 3 значениям
print(series_with_index[:3])
