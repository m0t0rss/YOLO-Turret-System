import sqlite3
import pandas as pd
import os

DB_PATH = os.path.join(os.path.dirname(__file__), "drone_logs.db")

# Підключаємося до бази
conn = sqlite3.connect(DB_PATH)

# Дізнаємося список таблиць
tables = pd.read_sql("SELECT name FROM sqlite_master WHERE type='table';", conn)
print(f"Таблиці в базі:{tables}")


# Візьмемо назву першої таблиці (наприклад, 'detections')
table_name = tables['name'][0]

# Зчитаємо всі дані з таблиці в DataFrame
df = pd.read_sql(f"SELECT * FROM {table_name}", conn)

print(f"весь список - {table_name}:")
print(df)

conn.close()
