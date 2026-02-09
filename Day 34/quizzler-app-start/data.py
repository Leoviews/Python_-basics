import requests

parameters={
    "amount":15,
    "type": "boolean"
}
# we took parameters from api link amount =15 and type=boolean
response = requests.get("https://opentdb.com/api.php?amount=15&type=boolean",params=parameters)
response.raise_for_status()
question_data= response.json()["results"]

