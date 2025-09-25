import requests
from config import OPENWEATHER_API_KEY

def get_weather(city: str) -> dict:
    """
    Fetch current weather data for a given city using OpenWeatherMap API.
    Returns a dictionary with weather description, temperature, and other details.
    """
    if not OPENWEATHER_API_KEY:
        raise ValueError("Missing OpenWeatherMap API key")

    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": OPENWEATHER_API_KEY,
        "units": "metric"
    }

    response = requests.get(url, params=params)
    if response.status_code != 200:
        raise Exception(f"Weather API error: {response.status_code} - {response.text}")

    data = response.json()
    weather_info = {
        "city": data.get("name"),
        "description": data["weather"][0]["description"],
        "temperature": data["main"]["temp"],
        "feels_like": data["main"]["feels_like"],
        "humidity": data["main"]["humidity"]
    }

    return weather_info