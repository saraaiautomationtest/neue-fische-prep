import requests
import json

cities = [
            {"name": "Ansbach", "lat": 49.30, "lon": 10.57},
            {"name": "Hamburg", "lat": 53.55, "lon": 9.99},
            {"name": "Munich", "lat": 48.14, "lon": 11.58}
        ]
    
class CityWeather:
    def __init__(self, city, temp, wind):
        self.city = city
        self.temp = temp 
        self.wind = wind     

    def is_cold(self):
        return True if self.temp < 10.0 else False

    def to_dict(self):
        return {
            "city": self.city,
            "temp": self.temp,
            "wind": self.wind,
            "is_cold": self.is_cold()
        }
def fetch_city_weather(city_dict):
    try:
        response = requests.get("https://api.open-meteo.com/v1/forecast", params={"latitude": city_dict["lat"], "longitude": city_dict["lon"], "current_weather": "true"}, timeout=5)
        response.raise_for_status()
        data = response.json()
        temp = data.get("current_weather", {}).get("temperature")
        wind = data.get("current_weather", {}).get("windspeed")
        city_weather_obj = CityWeather(city_dict["name"], temp, wind)
        return city_weather_obj
    except requests.exceptions.RequestException as Error:
        print(f"API call failed: {Error}")
        return None

weather_api_result = [fetch_city_weather(city) for city in cities]
weather_dict_summary = [result.to_dict() for result in weather_api_result if result is not None]

print(weather_dict_summary)

with open("germany_weather.json", "w", encoding="utf-8") as file:
    json.dump(weather_dict_summary, file, indent=2)
