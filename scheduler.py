import time
from src.fetcher import fetch_all
from src.database import init_db, save_weather
from src.alerts import check_and_alert

INTERVAL_MINUTES = 10

if __name__ == "__main__":
    init_db()
    print("Pipeline started. Fetching weather data...")
    while True:
        records = fetch_all()
        save_weather(records)
        check_and_alert(records)
        print(f"[OK] Data collected at {records[0]['timestamp']}")
        time.sleep(INTERVAL_MINUTES * 60)