import sys
sys.path.append(r'C:\Users\diana\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages')
import pandas as pd

# Создаем DataFrame с информацией о студентах
data = {
    'Имя': ['Анна', 'Борис', 'Виктор', 'Дарья', 'Елена'],
    'Возраст': [20, 22, 19, 21, 20],
    'Оценка': [85, 92, 78, 95, 88]
}
df_students = pd.DataFrame(data)

# Фильтрация: студенты старше 20 лет с оценкой выше 90
filtered_students = df_students[(df_students['Возраст'] >= 20) & (df_students['Оценка'] > 90)]

# Сортировка: по оценке в порядке убывания
sorted_students = df_students.sort_values(by='Оценка', ascending=False)

print("Отфильтрованные студенты:\n", filtered_students)
print("\nСтуденты, отсортированные по оценке:\n", sorted_students)