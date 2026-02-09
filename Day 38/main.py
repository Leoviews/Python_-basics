from calendar import month

import requests
from datetime import datetime

GENDER="male"
WEIGHT_KG="86"
HEIGHT_CM ="178"
AGE="23"

USERNAME="67f6a41b9bb69a542dbb8c71"
PROJECT_NAME="workouts"
SHEET_NAME="My Workouts"


APP_ID ="c0fdd94f"
API_KEY="f176bec2be0841f8e21974ddc720ede6"  #"f176bec2be0841f8e21974ddc720ede6	—"

exercise_endpoint="https://trackapi.nutritionix.com/v2/natural/exercise"
#https://api.sheety.co/username/projectName/sheetName
shetty_sheet_endpoint=f"https://api.sheety.co/{USERNAME}/{PROJECT_NAME}/{SHEET_NAME}"

headers={
    "x-app-id":APP_ID,
    "x-app-key":API_KEY,

}
exercise_text=(input("Tell me which exercises you did: "))
parameters={
    "query":exercise_text,
    "gender": GENDER,
    "weight_kg": WEIGHT_KG,
    "height_cm": HEIGHT_CM,
    "age": AGE

}

response=requests.post(url=shetty_sheet_endpoint,headers=headers,json=parameters)
response.raise_for_status()
result =response.json()




headers_sheet={
"Authorization": "Basic TGFpbjpUZWphc0AxMjM="
}


today=datetime.now()
now_date=today.strftime("%d/%m/s%Y")
now_time=today.strftime("%X")
sheet_input={}
for exercise in result["exercises"]:
    sheet_inputs={
        "SHEET_NAME":{
            "Date": now_date,
            "Time": now_time,
            "Exercise":exercise['name'].title(),
            "Duration":exercise['duration_min'],
            "Calories":exercise['nf_calories']


        }
    }

sheet_response=requests.post(url=shetty_sheet_endpoint,json=sheet_inputs,headers=headers_sheet,auth=(USERNAME,"Tejas@123"))
print(sheet_response.text)


# response=requests.get(url=shetty_sheet_endpoint,headers=headers)
# response.raise_for_status()
# data= response.json()
# print(data)

