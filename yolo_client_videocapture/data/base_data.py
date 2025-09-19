import sqlite3
from datetime import datetime
import os
import pandas as pd

DB_PATH = os.path.join(os.path.dirname(__file__), "drone_logs.db")

def log_object_position(center_x, center_y, status="found"):
    timestamp = datetime.now().isoformat()

    # Створюємо DataFrame з одним записом
    df = pd.DataFrame([{
        'timestamp': timestamp,
        'center_x': center_x,
        'center_y': center_y,
        'status': status
    }])

    # Підключаємося до бази
    with sqlite3.connect(DB_PATH) as conn:
        # Перевіряємо, чи існує таблиця detections
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS detections (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT,
                center_x INTEGER,
                center_y INTEGER,
                status TEXT
            )
        ''')
        conn.commit()

        # Записуємо DataFrame у таблицю detections
        # Якщо таблиця існує, додаємо нові рядки (append)
        df.to_sql('detections', conn, if_exists='append', index=False)
