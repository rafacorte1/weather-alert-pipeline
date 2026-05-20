import requests
from config import API_KEY, CITIES
import pandas as pd

def fetch_weather(city: str) -> dict:
    url = f"http://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()
    return {
        "city": city,
        "temp": data["main"]["temp"],
        "humidity": data["main"]["humidity"],
        "wind_speed": data["wind"]["speed"] * 3.6,  # m/s to km/h
        "description": data["weather"][0]["description"],
        "timestamp": pd.Timestamp.now()
    }

def fetch_all() -> list:
    return [fetch_weather(city) for city in CITIES]