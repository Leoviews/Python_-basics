import requests
import datetime as dt
import twilio
from twilio.rest import Client

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT="https://www.alphavantage.co/query"
NEWS_ENDPOINT="https://newsapi.org/v2/everything"


STOCK_API_KEY= "RHGAFHTGXCTJNDG8"
NEWS_API_KEY="3b6aef21b78d4b3ea0d593c62c2c383d"

### Twilio
TWILIO_SID ="AC3babef11c2cec3be3c246fcf11190110"
TWILIO_AUTH_TOKEN ="b3aec347a6dfedbd53780a73ffd7bcff"
api_key ="81b5b93f5ddefe03a09691b1304b7aba"

stock_param={
    "function":"TIME_SERIES_DAILY",
    "symbol":STOCK_NAME,
    "apikey":STOCK_API_KEY

}
response1=requests.get(STOCK_ENDPOINT,params=stock_param)
response1.raise_for_status()
stock_data = response1.json()["Time Series (Daily)"]
stock_data_list = [value for (key,value) in stock_data.items()]
yesterday_stock_data = stock_data_list[0]
yesterday_closing_price=yesterday_stock_data["4. close"]
print(yesterday_closing_price)

#day before yesterday price
day_before_yesterday=stock_data_list[1]
day_before_yesterday_closing_price=day_before_yesterday["4. close"]
print(day_before_yesterday_closing_price)

difference= (float(yesterday_closing_price)-float(day_before_yesterday_closing_price))
up_down=None
if difference>0:
    up_down="🔺"
else:
    up_down="🔻"

diff_percent = (difference/float(yesterday_closing_price)) *100
print(diff_percent)

if abs(diff_percent) >1:

    news_params={
        "qInTitle":COMPANY_NAME,
        "apikey":NEWS_API_KEY,
    }

    response2=requests.get(NEWS_ENDPOINT,params=news_params)
    response2.raise_for_status()
    articles = response2.json()["articles"]

    three_articles = articles[:3]
    # print(three_articles)

    "Headline:{article title}.\nBrief:{article description}"
    formatted_articles=[f"{STOCK_NAME}:{up_down}{diff_percent}%\nHeadline:{article['title']}.\nBrief:{article['description']}"for article in three_articles]


    client=Client(TWILIO_SID,TWILIO_AUTH_TOKEN)
    for article in formatted_articles:
        message = client.messages.create(
            body=article,
            from_="+17243023673", #from is reserved keyword in python so we cant use it
            to="+4915210579298"
        )



