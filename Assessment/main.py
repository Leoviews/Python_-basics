import sys
from PyQt5.QtWidgets import QApplication, QMessageBox
from app import WeatherDashboard

if __name__ == '__main__':
    app = QApplication(sys.argv)


    API_KEY = "077e10dd4c3dcd206458097fcb658be1"

    if API_KEY == "YOUR_API_KEY" or not API_KEY:
        QMessageBox.critical(None, "API Key Required",
                             "Please replace 'YOUR_API_KEY' with your actual OpenWeatherMap API key.")
        sys.exit(1)

    main_window = WeatherDashboard(API_KEY)
    main_window.show()
    sys.exit(app.exec_())