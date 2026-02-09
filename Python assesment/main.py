import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt
from api_handler import APIHandler
from file_manager import FileManager

API_KEY = "your_api_key_here"  # Replace with OpenWeatherMap API key

class WeatherApp:
    def __init__(self, root):
        self.api = APIHandler(API_KEY)
        self.file_manager = FileManager()

        self.root = root
        self.root.title("Weather Dashboard")

        # City input
        tk.Label(root, text="Enter City:").pack()
        self.city_entry = tk.Entry(root)
        self.city_entry.pack()

        # Buttons
        tk.Button(root, text="Get Weather", command=self.get_weather).pack()
        tk.Button(root, text="Save City", command=self.save_city).pack()
        tk.Button(root, text="Show Favorites", command=self.show_favorites).pack()

    def get_weather(self):
        city = self.city_entry.get()
        try:
            data = self.api.fetch_weather(city)

            temps = [item["main"]["temp"] for item in data["list"][:8]]
            times = [item["dt_txt"] for item in data["list"][:8]]

            plt.plot(times, temps, marker="o")
            plt.xticks(rotation=45)
            plt.title(f"Temperature Trend - {city}")
            plt.xlabel("Time")
            plt.ylabel("Temperature (°C)")
            plt.show()

        except Exception as e:
            messagebox.showerror("Error", str(e))

    def save_city(self):
        city = self.city_entry.get()
        if city:
            self.file_manager.save_city(city)
            messagebox.showinfo("Success", f"{city} saved to favorites!")

    def show_favorites(self):
        cities = self.file_manager.load_cities()
        if cities:
            messagebox.showinfo("Favorite Cities", ", ".join(cities))
        else:
            messagebox.showinfo("Favorite Cities", "No favorites saved yet.")

# Run the app
if __name__ == "__main__":
    root = tk.Tk()
    app = WeatherApp(root)
    root.mainloop()
