import tkinter as tk
from tkinter import messagebox
import json
import os
import urllib.request
from datetime import datetime, timedelta
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

class WeatherData:
    def __init__(self, api_key):
        self.api_key = api_key

    def get_current_weather(self, city):
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={self.api_key}&units=metric"
        try:
            with urllib.request.urlopen(url) as response:
                data = json.loads(response.read().decode())
                if data['cod'] == 200:
                    return data
                else:
                    raise ValueError(data.get('message', 'Error fetching weather'))
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return None

    def get_forecast(self, city):
        url = f"https://api.openweathermap.org/data/2.5/forecast?q={city}&appid={self.api_key}&units=metric"
        try:
            with urllib.request.urlopen(url) as response:
                data = json.loads(response.read().decode())
                if data['cod'] == '200':
                    return data
                else:
                    raise ValueError(data.get('message', 'Error fetching forecast'))
        except Exception as e:
            messagebox.showerror("Error", str(e))
            return None

class Favorites:
    def load(self):
        if os.path.exists('favorites.json'):
            with open('favorites.json', 'r') as f:
                return json.load(f)
        return ['New York']

    def save(self, cities):
        with open('favorites.json', 'w') as f:
            json.dump(cities, f)

class WeatherApp:
    def __init__(self, root, api_key):
        self.root = root
        self.root.title("Weather Dashboard")
        self.root.geometry("800x600")
        self.weather_data = WeatherData(api_key)
        self.favorites_manager = Favorites()
        self.favorites = self.favorites_manager.load()
        self.main_city = self.favorites[0] if self.favorites else 'New York'
        self.other_cities = ['Boston', 'Los Angeles', 'Chicago', 'Houston']
        self.city_labels = []
        self.week_labels = []
        self.create_gui()
        self.update_all()

    def update_current_weather(self):
        data = self.weather_data.get_current_weather(self.main_city)
        if data:
            temp = data['main']['temp']
            weather_desc = data['weather'][0]['description']
            day = datetime.now().strftime('%A')
            self.current_label.config(text=f"{temp} °C\n{day}\n{weather_desc.capitalize()}\n{self.main_city}, USA")
            self.precip_label.config(text=f"{data.get('rain', {}).get('1h', 0)} mm")
            self.wind_label.config(text=f"{data['wind']['speed']} km/h")
            self.humidity_label.config(text=f"{data['main']['humidity']}%")
            self.pressure_label.config(text=f"{data['main']['pressure']} hPa")

    def update_city_forecasts(self):
        for i, city in enumerate(self.other_cities):
            data = self.weather_data.get_current_weather(city)
            if data:
                temp = data['main']['temp']
                self.city_labels[i].config(text=f"{temp} °C\n{city}")

    def update_week_forecast(self):
        data = self.weather_data.get_forecast(self.main_city)
        if data:
            forecasts = data['list']
            daily_temps = {}
            current_date = datetime.now().date()
            for f in forecasts:
                dt = datetime.fromtimestamp(f['dt']).date()
                if dt >= current_date and dt <= current_date + timedelta(days=6):
                    if dt not in daily_temps:
                        daily_temps[dt] = []
                    daily_temps[dt].append(f['main']['temp'])
            days = []
            avg_temps = []
            for i in range(7):
                day = current_date + timedelta(days=i)
                temps = daily_temps.get(day, [])
                avg_temp = sum(temps) / len(temps) if temps else 0
                days.append(day.strftime('%a'))
                avg_temps.append(avg_temp)
                self.week_labels[i].config(text=f"{days[i]}\n{avg_temp:.1f} °C")

    def update_graph(self):
        data = self.weather_data.get_forecast(self.main_city)
        if data:
            forecasts = data['list'][:24]  # Next 24 hours (3-hour intervals x 8 = 24 hours)
            times = [datetime.fromtimestamp(f['dt']).strftime('%H:%M') for f in forecasts]
            temps = [f['main']['temp'] for f in forecasts]
            fig, ax = plt.subplots(figsize=(5, 3))
            ax.plot(times, temps, marker='o')
            ax.set_xlabel('Time')
            ax.set_ylabel('Temp °C')
            ax.set_title('Temperature Trend')
            ax.tick_params(axis='x', rotation=45)
            for widget in self.graph_frame.winfo_children():
                widget.destroy()
            canvas = FigureCanvasTkAgg(fig, master=self.graph_frame)
            canvas.draw()
            canvas.get_tk_widget().pack()

    def search_city(self):
        city = self.search_entry.get().strip()
        if city:
            data = self.weather_data.get_current_weather(city)
            if data:
                if city not in self.favorites:
                    self.favorites.append(city)
                    self.favorites_manager.save(self.favorites)
                self.main_city = city
                self.update_all()
            else:
                messagebox.showerror("Error", "City not found")

    def update_all(self):
        self.update_current_weather()
        self.update_city_forecasts()
        self.update_week_forecast()
        self.update_graph()

    def create_gui(self):
        # Home Frame
        home_frame = tk.Frame(self.root, bg='purple')
        home_frame.pack(fill=tk.BOTH, expand=True)

        # Current Weather
        self.current_label = tk.Label(home_frame, text="", font=('Arial', 24), bg='purple', fg='white')
        self.current_label.pack(pady=10)

        # City Forecasts
        city_frame = tk.Frame(home_frame, bg='purple')
        city_frame.pack()
        for city in self.other_cities:
            label = tk.Label(city_frame, text="", font=('Arial', 12), bg='purple', fg='white')
            label.pack(side=tk.LEFT, padx=10)
            self.city_labels.append(label)

        # Week Forecast
        week_frame = tk.Frame(home_frame, bg='purple')
        week_frame.pack()
        for _ in range(7):
            label = tk.Label(week_frame, text="", font=('Arial', 12), bg='purple', fg='white')
            label.pack(side=tk.LEFT, padx=5)
            self.week_labels.append(label)

        # Statistics
        stats_frame = tk.Frame(home_frame, bg='purple')
        stats_frame.pack(pady=10)
        tk.Label(stats_frame, text="Precipitation", bg='purple', fg='white').pack(side=tk.LEFT, padx=10)
        self.precip_label = tk.Label(stats_frame, text="", bg='purple', fg='white')
        self.precip_label.pack(side=tk.LEFT, padx=10)
        tk.Label(stats_frame, text="Wind", bg='purple', fg='white').pack(side=tk.LEFT, padx=10)
        self.wind_label = tk.Label(stats_frame, text="", bg='purple', fg='white')
        self.wind_label.pack(side=tk.LEFT, padx=10)
        tk.Label(stats_frame, text="Humidity", bg='purple', fg='white').pack(side=tk.LEFT, padx=10)
        self.humidity_label = tk.Label(stats_frame, text="", bg='purple', fg='white')
        self.humidity_label.pack(side=tk.LEFT, padx=10)
        tk.Label(stats_frame, text="Pressure", bg='purple', fg='white').pack(side=tk.LEFT, padx=10)
        self.pressure_label = tk.Label(stats_frame, text="", bg='purple', fg='white')
        self.pressure_label.pack(side=tk.LEFT, padx=10)

        # Graph
        self.graph_frame = tk.Frame(home_frame, bg='purple')
        self.graph_frame.pack(pady=10)

        # Search
        search_frame = tk.Frame(home_frame, bg='purple')
        search_frame.pack()
        self.search_entry = tk.Entry(search_frame)
        self.search_entry.pack(side=tk.LEFT)
        tk.Button(search_frame, text="Search City", command=self.search_city).pack(side=tk.LEFT)

# Replace with your OpenWeatherMap API key
API_KEY = "your_openweathermap_api_key_here"

root = tk.Tk()
app = WeatherApp(root, API_KEY)
root.mainloop()