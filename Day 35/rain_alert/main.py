import requests
from twilio.rest import Client

api_key ="81b5b93f5ddefe03a09691b1304b7aba"
#OWM open weather map
OWN_endpoint="https://api.openweathermap.org/data/2.5/forecast"
#"https://api.openweathermap.org/data/2.5/forecast?lat=52.520008&lon=13.404954&appid={api_key}"

#twilio site
account_sid ="AC3babef11c2cec3be3c246fcf11190110"
auth_token ="b3aec347a6dfedbd53780a73ffd7bcff"
weather_params ={
    "lat":52.520008,
    "lon":13.404954,
    "appid":api_key,
    "cnt":4 # we only care about 4 forecast no need to think about next days forecast
}
response = requests.get(OWN_endpoint,params=weather_params)
response.raise_for_status()
weather_data = response.json()
count=4


###################################################
##################################################
################################################## simple approach
# for i in range(count):
#     if weather_data["list"][0]["weather"][0]["id"] <700:
#         print("Bring Umbrella")


#####################################
##############################################
##############################################Good way
will_rain=False
for hour_data in weather_data["list"]:
    condition_code= hour_data["weather"][0]["id"]
    if int(condition_code) <700:
        will_rain=True
if will_rain:
    client = Client(account_sid,auth_token)
    message = client.messages.create(
        body="It's going to rain today, Remember to bring an umbrella☂️",
        from_ ="+17243023673",
        to="+4915210579298"
    )
    print(message.status)

