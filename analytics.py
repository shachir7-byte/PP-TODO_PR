import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

connection = sqlite3.connect('db.sqlite3')

query = "SELECT id, title, status, priority FROM tasks_task"
df = pd.read_sql_query(query, connection)

connection.close()

print("=== КРАТКИЙ АНАЛИТИЧЕСКИЙ ОТЧЕТ ===")
print(f"Всего задач в системе: {len(df)}")

priority_counts = df['priority'].value_counts()
print("\nРаспределение задач по приоритетам:")
print(priority_counts.to_string())

status_counts = df['status'].value_counts()
print("\nРаспределение задач по статусам:")
print(status_counts.to_string())

plt.figure(figsize=(6, 4))
priority_counts.plot(kind='bar', color=['red', 'blue', 'green'])
plt.title('Распределение задач по приоритетам')
plt.xlabel('Приоритет')
plt.ylabel('Количество задач')
plt.tight_layout()

plt.savefig('priority_chart.png')
print("\nГрафик успешно сохранен в файл priority_chart.png")