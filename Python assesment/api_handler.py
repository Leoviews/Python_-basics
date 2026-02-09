import requests

class APIHandler:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "http://api.openweathermap.org/data/2.5/forecast"

    def fetch_weather(self, city):
        try:
            params = {"q": city, "appid": self.api_key, "units": "metric"}
            response = requests.get(self.base_url, params=params)
            data = response.json()

            if data["cod"] != "200":
                raise ValueError(data.get("message", "City not found"))

            return data
        except Exception as e:
            raise RuntimeError(f"API Error: {e}")
