import json
import os

class FileManager:
    def __init__(self, filename="favorites.json"):
        self.filename = filename

    def save_city(self, city):
        cities = self.load_cities()
        if city not in cities:
            cities.append(city)
            with open(self.filename, "w") as f:
                json.dump(cities, f)

    def load_cities(self):
        if os.path.exists(self.filename):
            with open(self.filename, "r") as f:
                return json.load(f)
        return []
