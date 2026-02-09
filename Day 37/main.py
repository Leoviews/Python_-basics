from http.client import responses

import requests
from datetime import datetime

USERNAME="leo192601"
TOKEN="jdafilgilfugeifbiyrfgf"
GRAPH_ID ="graph01"

pixela_endpoint = "https://pixe.la/v1/users"

user_params={
    "token": TOKEN,
    "username": USERNAME,
    "agreeTermsOfService":"yes",
    "notMinor":"yes"
}

#


graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"

graph_config={
    "id": GRAPH_ID,
    "name": "Cycling Graph",
    "unit": "Km",
    "type": "float",
    "color": "ajisai"
}
headers={
    "X-USER-TOKEN":TOKEN
}
# response1=requests.post(url=graph_endpoint,json=graph_config,headers=headers)
# print(response.text)


# endpoint for pixel creation /v1/users/<username>/graphs/<graphID>
pixel_creation= f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}"

today = datetime.now()
yesterday = datetime(year=2025,month=4,day=7)# for a specific time

print(today.strftime("%Y%m%d"))
pixel_data={
    "date":today.strftime("%Y%m%d"),
    "quantity":"9.74"
}

response = requests.post(url=pixel_creation,json=pixel_data,headers=headers)
print(response.text)


#put method -/v1/users/<username>/graphs/<graphID>/<yyyyMMdd>

update_endpoint=f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}/{today.strftime("%Y%m%d")}"

new_pixel_data={
    "quantity":"4.5"
}
# response=requests.put(url=update_endpoint,json=new_pixel_data,headers=headers)
# print(response.text)


# DELETE /v1/users/<username>/graphs/<graphID>/<yyyyMMdd>

delete_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs/{GRAPH_ID}/{yesterday.strftime("%Y%m%d")}"

# response = requests.delete(url=delete_endpoint,headers=headers)
# print(response.text)