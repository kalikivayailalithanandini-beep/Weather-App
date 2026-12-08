import requests
import os

API_KEY = os.getenv("280db7c6896c7598eb3b3028a8b79744")
API_KEY = "280db7c6896c7598eb3b3028a8b79744"

def get_weather(city):

    url = "https://api.openweathermap.org/data/2.5/weather"

    params = {
        "q": city,
        "appid": API_KEY,
        "units": "metric"
    }

    try:
        response = requests.get(url, params=params, timeout=10)
        data = response.json()

        if response.status_code == 200:
            return {
                "city": data["name"],
                "temperature": data["main"]["temp"],
                "humidity": data["main"]["humidity"],
                "description": data["weather"][0]["description"],
                "wind": data["wind"]["speed"]
            }

        print("Error:", data.get("message", "Unable to fetch weather"))
        return None

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)
        return None