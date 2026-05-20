import sqlite3
import pandas as pd

DB_PATH = "data/weather_history.db"

def init_db():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS weather (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT,
            temp REAL,
            humidity REAL,
            wind_speed REAL,
            description TEXT,
            timestamp TEXT
        )
    """)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS alerts (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            city TEXT,
            alert_type TEXT,
            value REAL,
            threshold REAL,
            timestamp TEXT
        )
    """)
    conn.commit()
    conn.close()

def save_weather(records: list):
    conn = sqlite3.connect(DB_PATH)
    df = pd.DataFrame(records)
    df.to_sql("weather", conn, if_exists="append", index=False)
    conn.close()

def save_alert(alert: dict):
    conn = sqlite3.connect(DB_PATH)
    pd.DataFrame([alert]).to_sql("alerts", conn, if_exists="append", index=False)
    conn.close()

def get_history(hours: int = 24) -> pd.DataFrame:
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql(f"""
        SELECT * FROM weather
        WHERE timestamp >= datetime('now', '-{hours} hours')
        ORDER BY timestamp DESC
    """, conn)
    conn.close()
    return df

def get_alerts() -> pd.DataFrame:
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql("SELECT * FROM alerts ORDER BY timestamp DESC", conn)
    conn.close()
    return df