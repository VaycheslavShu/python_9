import json
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------- Этап 1–2. Загрузка и анализ ----------


with open("events.json", encoding="utf-8") as f:
    data = json.load(f)

df = pd.DataFrame(data["events"])

df["timestamp"] = pd.to_datetime(df["timestamp"])

print("Первые строки:")
print(df.head(), "\n")

print("Информация о датафрейме:")
print(df.info(), "\n")

# Распределение событий по типам (signature)
counts = df["signature"].value_counts()
print("Распределение по signature:")
print(counts, "\n")

print("Доля каждого типа, %:")
print((counts / len(df) * 100).round(2))

# ---------- Этап 3. Визуализация ----------

sns.set_theme(style="whitegrid")

counts_df = (
    counts.rename_axis("signature")
          .reset_index(name="count")
)

plt.figure(figsize=(12, 6))
sns.barplot(
    data=counts_df,
    y="signature",
    x="count",
    palette="viridis"
)

plt.title("Распределение событий ИБ по типам (signature)")
plt.xlabel("Количество событий")
plt.ylabel("Тип события (signature)")

for i, v in enumerate(counts_df["count"]):
    plt.text(v + 0.05, i, str(v), va="center", fontsize=9)

plt.tight_layout()
plt.savefig("signature_distribution.png", dpi=150)
plt.show()