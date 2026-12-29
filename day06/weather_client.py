import requests

def get_current_weather(lat, lon):
    try:
        # Code that might fail goes inside 'try'
        response = requests.get("https://api.open-meteo.com/v1/forecast", params={"latitude": lat, "longitude": lon, "current_weather": "true"}, timeout=5)
        response.raise_for_status()# Raises an error if HTTP status is 4xx or 5xx
        data = response.json()
        temp = data.get("current_weather", {}).get("temperature")
        wind = data.get("current_weather", {}).get("windspeed")
        return {"temp": temp, "wind": wind}
    except requests.exceptions.RequestException as Error:
        # Fallback action if anything goes wrong with the network/API
        print(f"API call failed: {Error}")

weather_result = get_current_weather(49.30, 10.57)
print(weather_result)