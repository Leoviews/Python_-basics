import requests
import json
import os
from PyQt5.QtWidgets import QMessageBox

class WeatherFetcher:
    """Handles all API requests to the OpenWeatherMap API."""
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5/"

    def get_current_weather(self, city):
        """Fetches current weather data for a given city."""
        try:
            url = f"{self.base_url}weather?q={city}&appid={self.api_key}&units=metric"
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            if response.status_code == 404:
                raise ValueError("City not found. Please check the spelling.")
            else:
                raise IOError(f"API request failed: {e}")
        except requests.exceptions.RequestException as e:
            raise IOError(f"Network error: {e}")

    def get_forecast(self, city):
        """Fetches 5-day weather forecast data."""
        try:
            url = f"{self.base_url}forecast?q={city}&appid={self.api_key}&units=metric"
            response = requests.get(url)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            if response.status_code == 404:
                raise ValueError("City not found. Please check the spelling.")
            else:
                raise IOError(f"API request failed: {e}")
        except requests.exceptions.RequestException as e:
            raise IOError(f"Network error: {e}")

class FavoriteManager:
    """Manages saving and loading a list of favorite cities."""
    def __init__(self, filename="favorites.json"):
        self.filename = filename

    def save_favorites(self, cities):
        """Saves a list of favorite cities to a JSON file."""
        try:
            with open(self.filename, 'w') as f:
                json.dump(cities, f)
        except IOError as e:
            QMessageBox.warning(None, "File Error", f"Could not save favorites: {e}")

    def load_favorites(self):
        """Loads favorite cities from a JSON file."""
        try:
            if os.path.exists(self.filename):
                with open(self.filename, 'r') as f:
                    return json.load(f)
            return []
        except (IOError, json.JSONDecodeError) as e:
            QMessageBox.warning(None, "File Error", f"Could not load favorites: {e}")
            return []