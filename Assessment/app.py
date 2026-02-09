import sys
from datetime import datetime
from functools import partial

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QLabel, QLineEdit, QPushButton, QFrame, QListWidget, QListWidgetItem,
    QMessageBox, QSizePolicy
)
from PyQt5.QtGui import QFont, QPixmap, QBrush, QPalette, QImage
from PyQt5.QtCore import Qt, QSize

# This line assumes you have an 'api.py' file with the necessary classes
from api import WeatherFetcher, FavoriteManager


# Main Application Window
# ==============================================================================

class WeatherDashboard(QMainWindow):
    def __init__(self, api_key):
        super().__init__()
        self.setWindowTitle("Weather Dashboard")
        self.setGeometry(100, 100, 1280, 550)
        self.setMinimumSize(1000, 500)

        self.set_background_image("sky_clouds.png")

        self.weather_fetcher = WeatherFetcher(api_key)
        self.favorite_manager = FavoriteManager()

        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QVBoxLayout(self.central_widget)
        self.main_layout.setContentsMargins(20, 20, 20, 20)
        self.main_layout.setSpacing(20)

        self.setup_ui()
        self.load_favorite_cities()

    def set_background_image(self, image_path):
        try:
            oImage = QImage(image_path)
            sImage = oImage.scaled(self.size(), Qt.IgnoreAspectRatio, Qt.SmoothTransformation)
            palette = QPalette()
            palette.setBrush(QPalette.Window, QBrush(sImage))
            self.setPalette(palette)
        except Exception as e:
            print(f"Error setting background image: {e}")
            self.setStyleSheet("background-color: #87CEEB;")

    def resizeEvent(self, event):
        super().resizeEvent(event)
        self.set_background_image("sky_clouds.png")

    def setup_ui(self):
        # --- Top Section: Search and Current Weather ---
        top_section_frame = QFrame()
        top_section_frame.setStyleSheet("""
            QFrame {
                background-color: rgba(255, 255, 255, 0.75);
                border-radius: 20px;
                padding: 20px;
            }
            QLabel { background-color: transparent; color: #2C3E50; }
        """)
        top_section_layout = QHBoxLayout(top_section_frame)

        # -- Left Panel (Search & Buttons) --
        left_panel_layout = QVBoxLayout()
        left_panel_layout.setSpacing(15)
        self.search_bar = QLineEdit()
        self.search_bar.setPlaceholderText("Search for a location...")
        self.search_bar.setFont(QFont("Arial", 14))
        self.search_bar.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ccc; border-radius: 10px;
                padding: 10px; background-color: #fff; min-width: 350px;
            }
            QLineEdit:focus { border: 2px solid #3498DB; }
        """)
        self.search_bar.returnPressed.connect(self.search_weather)
        left_panel_layout.addWidget(self.search_bar)

        button_layout = QHBoxLayout()
        search_button = QPushButton("Search")
        add_favorite_button = QPushButton("☆ Add Favorite")

        common_button_style = """
            QPushButton {
                background-color: #3498DB; color: white; border-radius: 10px;
                padding: 10px 15px; border: none; font-weight: bold;
            }
            QPushButton:hover { background-color: #2980B9; }
        """
        search_button.setStyleSheet(common_button_style)
        add_favorite_button.setStyleSheet(common_button_style)
        search_button.setFont(QFont("Arial", 12))
        add_favorite_button.setFont(QFont("Arial", 12))
        button_layout.addWidget(search_button)
        button_layout.addWidget(add_favorite_button)
        button_layout.addStretch()
        search_button.clicked.connect(self.search_weather)
        add_favorite_button.clicked.connect(self.add_to_favorites)
        left_panel_layout.addLayout(button_layout)
        left_panel_layout.addStretch()

        # -- Right Panel (Current Weather) --
        right_panel_layout = QVBoxLayout()
        right_panel_layout.setAlignment(Qt.AlignRight)
        self.city_label = QLabel("City: N/A")
        self.city_label.setFont(QFont("Arial", 28, QFont.Bold))
        self.current_temp_label = QLabel("--°C")
        self.current_temp_label.setFont(QFont("Arial", 72, QFont.Bold))
        self.description_label = QLabel("Condition: N/A")
        self.description_label.setFont(QFont("Arial", 18))
        self.details_label = QLabel("Humidity: --% | Wind: -- km/h")
        self.details_label.setFont(QFont("Arial", 14))
        for label in [self.city_label, self.current_temp_label, self.description_label, self.details_label]:
            label.setAlignment(Qt.AlignRight)
            right_panel_layout.addWidget(label)

        top_section_layout.addLayout(left_panel_layout, 1)
        top_section_layout.addLayout(right_panel_layout, 1)

        # --- Middle Section ---
        middle_section_layout = QHBoxLayout()
        list_widget_style = """
            QFrame {
                background-color: rgba(255, 255, 255, 0.75); border-radius: 20px; padding: 20px;
            }
            QLabel { font-size: 18px; font-weight: bold; color: #2C3E50; margin-bottom: 10px; }
            QListWidget { border: none; background-color: transparent; color: #34495E; }
            /* Note: Item-specific styles are handled by the custom widget now */
        """
        forecast_frame = QFrame()
        forecast_frame.setStyleSheet(list_widget_style)
        forecast_layout = QVBoxLayout(forecast_frame)
        forecast_layout.addWidget(QLabel("5-Day Forecast"), alignment=Qt.AlignCenter)
        self.forecast_list = QListWidget()
        self.forecast_list.setFont(QFont("Arial", 14))
        forecast_layout.addWidget(self.forecast_list)

        favorites_frame = QFrame()
        favorites_frame.setStyleSheet(list_widget_style)
        favorites_layout = QVBoxLayout(favorites_frame)
        favorites_layout.addWidget(QLabel("Favorite Cities"), alignment=Qt.AlignCenter)
        self.favorites_list = QListWidget()
        self.favorites_list.itemClicked.connect(self.load_weather_from_favorites)
        favorites_layout.addWidget(self.favorites_list)

        middle_section_layout.addWidget(forecast_frame, 2)
        middle_section_layout.addWidget(favorites_frame, 1)

        self.main_layout.addWidget(top_section_frame)
        self.main_layout.addLayout(middle_section_layout)

    def search_weather(self):
        city = self.search_bar.text().strip()
        if not city:
            QMessageBox.warning(self, "Input Error", "Please enter a city name.")
            return
        try:
            current_data = self.weather_fetcher.get_current_weather(city)
            forecast_data = self.weather_fetcher.get_forecast(city)
            self.display_current_weather(current_data)
            self.display_forecast(forecast_data)
        except (ValueError, IOError) as e:
            QMessageBox.critical(self, "Error", str(e))

    def display_current_weather(self, data):
        try:
            city_name = data['name']
            temp = data['main']['temp']
            description = data['weather'][0]['description']
            humidity = data['main']['humidity']
            wind_speed = data['wind']['speed']
            self.city_label.setText(f"{city_name}")
            self.current_temp_label.setText(f"{temp:.1f}°C")
            self.description_label.setText(f"{description.title()}")
            self.details_label.setText(f"Humidity: {humidity}% | Wind: {wind_speed * 3.6:.1f} km/h")
        except KeyError as e:
            QMessageBox.critical(self, "Data Error", f"Missing data in API response: {e}")

    def display_forecast(self, data):
        self.forecast_list.clear()
        daily_forecasts = {}
        for item in data['list']:
            date = datetime.fromtimestamp(item['dt']).date()
            if date not in daily_forecasts:
                daily_forecasts[date] = item
        for i, (date, item) in enumerate(daily_forecasts.items()):
            if i >= 5: break
            day_name = date.strftime('%a, %b %d')
            temp_min = item['main']['temp_min']
            temp_max = item['main']['temp_max']
            description = item['weather'][0]['description']
            forecast_str = f"{day_name}: {temp_min:.1f}°C - {temp_max:.1f}°C, {description.title()}"
            self.forecast_list.addItem(forecast_str)

    def add_to_favorites(self):
        city = self.search_bar.text().strip().title()
        if not city:
            QMessageBox.warning(self, "Input Error", "Please enter a city name to add.")
            return
        favorites = self.favorite_manager.load_favorites()
        if city not in favorites:
            favorites.append(city)
            self.favorite_manager.save_favorites(favorites)
            self.update_favorites_list(favorites)
            QMessageBox.information(self, "Success", f"'{city}' added to favorites.")
        else:
            QMessageBox.information(self, "Info", f"'{city}' is already in your favorites.")

    def remove_favorite(self, city_to_remove):
        """Removes a specific city from the favorites list."""
        reply = QMessageBox.question(self, 'Confirm Removal',
                                     f"Are you sure you want to remove '{city_to_remove}' from your favorites?",
                                     QMessageBox.Yes | QMessageBox.No, QMessageBox.No)

        if reply == QMessageBox.Yes:
            favorites = self.favorite_manager.load_favorites()
            if city_to_remove in favorites:
                favorites.remove(city_to_remove)
                self.favorite_manager.save_favorites(favorites)
                self.load_favorite_cities()  # Reload to refresh the UI
                QMessageBox.information(self, "Success", f"'{city_to_remove}' has been removed from favorites.")

    def load_favorite_cities(self):
        favorites = self.favorite_manager.load_favorites()
        self.update_favorites_list(favorites)

    def update_favorites_list(self, favorites):
        """Clears and rebuilds the favorites list with custom widgets."""
        self.favorites_list.clear()
        for city in favorites:
            # Create a custom widget for each row
            item = QListWidgetItem(self.favorites_list)
            row_widget = QWidget()
            row_layout = QHBoxLayout(row_widget)
            row_layout.setContentsMargins(5, 5, 5, 5)  # Add some padding

            city_label = QLabel(city)
            city_label.setFont(QFont("Arial", 14))

            delete_button = QPushButton("✕")  # A better cross symbol
            delete_button.setFixedSize(24, 24)
            delete_button.setStyleSheet("""
                QPushButton {
                    border: none;
                    border-radius: 12px;
                    background-color: #E74C3C;
                    color: white;
                    font-weight: bold;
                    font-size: 14px;
                }
                QPushButton:hover {
                    background-color: #C0392B;
                }
            """)

            # Use a lambda to pass the correct city name to the remove function
            delete_button.clicked.connect(lambda checked, c=city: self.remove_favorite(c))

            row_layout.addWidget(city_label)
            row_layout.addStretch()
            row_layout.addWidget(delete_button)

            # Store the city name in the item's data for easy access
            item.setData(Qt.UserRole, city)
            item.setSizeHint(row_widget.sizeHint())
            self.favorites_list.setItemWidget(item, row_widget)

    def load_weather_from_favorites(self, item):
        """Loads weather when a favorite city is clicked, using data stored in the item."""
        city = item.data(Qt.UserRole)
        if city:
            self.search_bar.setText(city)
            self.search_weather()



# Application Entry Point
# ==============================================================================
if __name__ == "__main__":
    app = QApplication(sys.argv)
    api_key = "YOUR_OPENWEATHERMAP_API_KEY"
    window = WeatherDashboard(api_key)
    window.show()
    sys.exit(app.exec_())