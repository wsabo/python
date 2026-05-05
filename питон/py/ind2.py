import sys
sys.path.append(r'C:\Users\diana\AppData\Local\Python\pythoncore-3.14-64\Lib\site-packages')

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk
import numpy as np

# ==========================================
# 1. Импорт и очистка данных
# ==========================================

df = pd.read_csv("train.csv")

# Преобразование даты
df["Order Date"] = pd.to_datetime(df["Order Date"], dayfirst=True)

# Очистка
df = df.drop_duplicates()
df = df.fillna(0)

# Если нет Profit — создаём
if "Profit" not in df.columns:
    df["Profit"] = df["Sales"] * 0.15

# Расчет отношения прибыли
df["profit_ratio"] = df["Profit"] / df["Sales"]
df["profit_ratio"] = df["profit_ratio"].replace([np.inf, -np.inf], 0)

# Формат даты для Elasticsearch
df["Order Date"] = df["Order Date"].dt.strftime("%Y-%m-%d")

print("Данные успешно очищены.")

# ==========================================
# 2. Анализ и агрегации
# ==========================================

sales_category = df.groupby("Category")["Sales"].sum().reset_index()
profit_region = df.groupby("Region")["Profit"].sum().reset_index()

df["Month"] = pd.to_datetime(df["Order Date"]).dt.to_period("M").astype(str)
monthly_sales = df.groupby("Month")["Sales"].sum().reset_index()

# ==========================================
# 3. Визуализация
# ==========================================

plt.figure(figsize=(12,10))

plt.subplot(2,2,1)
sns.lineplot(data=monthly_sales, x="Month", y="Sales")
plt.title("Trend Vânzări")
plt.xticks(rotation=45)

plt.subplot(2,2,2)
sns.barplot(data=profit_region, x="Region", y="Profit")
plt.title("Profit pe Regiuni")

plt.subplot(2,2,3)
sns.boxplot(y=df["Sales"])
plt.title("Distribuție Vânzări")
plt.yscale('log')

plt.subplot(2,2,4)
sns.heatmap(df[["Sales","Profit","profit_ratio"]].corr(), annot=True, cmap="coolwarm")
plt.title("Corelație")

plt.tight_layout()
plt.show()

# ==========================================
# 4. Подключение к Elasticsearch
# ==========================================

es = Elasticsearch("http://localhost:9200")

index_name = "carabibi"

mapping = {
    "properties": {
        "Order Date": {"type": "date"},
        "Category": {"type": "keyword"},
        "Region": {"type": "keyword"},
        "Sales": {"type": "float"},
        "Profit": {"type": "float"},
        "profit_ratio": {"type": "float"},
        "Product Name": {"type": "text"}
    }
}

# Удаляем индекс если существует
try:
    es.indices.delete(index=index_name)
except:
    pass

# Создаем индекс
es.indices.create(index=index_name, mappings=mapping)

print("Индекс создан")

# ==========================================
# 5. Загрузка данных
# ==========================================

actions = []

for _, row in df.iterrows():
    actions.append({
        "_index": index_name,
        "_source": row.to_dict()
    })

bulk(es, actions)

print("Данные успешно загружены")