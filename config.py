from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("API_KEY")
EMAIL_SENDER = os.getenv("EMAIL_SENDER")
EMAIL_PASSWORD = os.getenv("EMAIL_PASSWORD")
EMAIL_RECEIVER = os.getenv("EMAIL_RECEIVER")

CITIES = ["New York", "Los Angeles", "Chicago"]

THRESHOLDS = {
    "temp_max": 35,       # °C
    "temp_min": 0,        # °C
    "humidity_max": 90,   # %
    "wind_speed_max": 50  # km/h
}