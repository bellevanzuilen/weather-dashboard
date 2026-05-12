import requests
import urllib3
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

console = Console()

def get_weather(city):
    # Get coordinates
    try:
        geocoding_url = f"https://geocoding-api.open-meteo.com/v1/search?name={city}&count=1"
        
        geo_data = requests.get(geocoding_url, verify=False).json()

        location = geo_data["results"][0]
        lat = location["latitude"]
        lon = location["longitude"]
        country = location["country"]

        # Get weather
        weather_url = f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current=temperature_2m,wind_speed_10m,relative_humidity_2m,weathercode"
        weather_data = requests.get(weather_url, verify=False).json()
        current = weather_data["current"]

        # Weather condition lookup
        conditions = {
            0: "Clear sky ☀️", 1: "Mainly clear 🌤️", 2: "Partly cloudy ⛅",
            3: "Overcast ☁️", 45: "Foggy 🌫️", 51: "Light drizzle 🌦️",
            61: "Light rain 🌧️", 63: "Moderate rain 🌧️", 71: "Light snow 🌨️",
            80: "Rain showers 🌦️", 95: "Thunderstorm ⛈️"
        }
        condition = conditions.get(current["weathercode"], "Unknown")

        return {
            "city": city,
            "country": country,
            "temperature": current["temperature_2m"],
            "humidity": current["relative_humidity_2m"],
            "wind_speed": current["wind_speed_10m"],
            "condition": conditions.get(current["weathercode"], "Unknown")
        }
    except Exception:
            return  {}


