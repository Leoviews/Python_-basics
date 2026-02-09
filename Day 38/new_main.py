import requests
from datetime import datetime
import os
GENDER = "male"
WEIGHT_KG = 86
HEIGHT_CM = 178
AGE = 23

USERNAME="Lain"
PROJECT_NAME="workouts"
SHEET_NAME="My Workouts"

APP_ID ="c0fdd94f"
API_KEY="f176bec2be0841f8e21974ddc720ede6"

exercise_endpoint="https://trackapi.nutritionix.com/v2/natural/exercise"
shetty_sheet_endpoint=f"https://api.sheety.co/{USERNAME}/{PROJECT_NAME}/{SHEET_NAME}"
exercise_text = input("Tell me which exercises you did: ")

headers = {
    "x-app-id": APP_ID,
    "x-app-key": API_KEY,
}

parameters = {
    "query": exercise_text,
    "gender": GENDER,
    "weight_kg": WEIGHT_KG,
    "height_cm": HEIGHT_CM,
    "age": AGE
}

response = requests.post(exercise_endpoint, json=parameters, headers=headers)
response.raise_for_status()
result = response.json()

################### Start of Step 4 Solution ######################

today_date = datetime.now().strftime("%d/%m/%Y")
now_time = datetime.now().strftime("%X")

for exercise in result["exercises"]:
    sheet_inputs = {
        "workout": {
            "date": today_date,
            "time": now_time,
            "exercise": exercise["name"].title(),
            "duration": exercise["duration_min"],
            "calories": exercise["nf_calories"]
        }
    }

    #No authentication
    # sheet_response = requests.post(url=shetty_sheet_endpoint, json=sheet_inputs)

    #basic
    sheet_response = requests.post(
        url="https://api.sheety.co/67f6a41b9bb69a542dbb8c71/workouts/myworkouts",
        json=sheet_inputs,
        auth=(
            USERNAME,"Tejas@123",
        )
    )

    # # Bearer Token Authentication
    # bearer_headers = {
    #     "Authorization": "Bearer TGFpbjpUZWphc0AxMjM="
    # }
    # sheet_response = requests.post(
    #     url=shetty_sheet_endpoint,
    #     json=sheet_inputs,
    #     headers=bearer_headers)