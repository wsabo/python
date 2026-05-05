import sys
sys.path.append(r'C:\Users\diana\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages')
import pandas as pd

data = [10, 20, 30, 40, 50]
series = pd.Series(data)

index = ['a', 'b', 'c', 'd', 'e']
ser = pd.Series(data, index=index)
print(ser['c'])