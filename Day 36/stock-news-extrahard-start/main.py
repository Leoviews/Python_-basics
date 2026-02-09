import os
import requests
from dotenv import load_dotenv
from twilio.rest import Client

load_dotenv()

STOCK_NAME = "TSLA"
COMPANY_NAME = "Tesla Inc"

STOCK_ENDPOINT = "https://www.alphavantage.co/query"
NEWS_ENDPOINT = "https://newsapi.org/v2/everything"

STOCK_API_KEY = os.getenv("ALPHAVANTAGE_API_KEY")
NEWS_API_KEY = os.getenv("NEWS_API_KEY")

TWILIO_SID = os.getenv("TWILIO_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_FROM = os.getenv("TWILIO_FROM")
TWILIO_TO = os.getenv("TWILIO_TO")

if not all([STOCK_API_KEY, NEWS_API_KEY, TWILIO_SID, TWILIO_AUTH_TOKEN, TWILIO_FROM, TWILIO_TO]):
    raise ValueError("Missing one or more environment variables. Check your .env file.")

stock_param = {
    "function": "TIME_SERIES_DAILY",
    "symbol": STOCK_NAME,
    "apikey": STOCK_API_KEY
}

response1 = requests.get(STOCK_ENDPOINT, params=stock_param)
response1.raise_for_status()
stock_data = response1.json()["Time Series (Daily)"]

stock_data_list = [value for (key, value) in stock_data.items()]
yesterday_closing_price = float(stock_data_list[0]["4. close"])
day_before_yesterday_closing_price = float(stock_data_list[1]["4. close"])

difference = yesterday_closing_price - day_before_yesterday_closing_price
up_down = "🔺" if difference > 0 else "🔻"

diff_percent = (difference / yesterday_closing_price) * 100

if abs(diff_percent) > 1:
    news_params = {
        "qInTitle": COMPANY_NAME,
        "apiKey": NEWS_API_KEY,   # NOTE: NewsAPI uses apiKey (capital K)
    }

    response2 = requests.get(NEWS_ENDPOINT, params=news_params)
    response2.raise_for_status()
    articles = response2.json()["articles"][:3]

    formatted_articles = [
        f"{STOCK_NAME}: {up_down}{abs(diff_percent):.2f}%\n"
        f"Headline: {a['title']}\n"
        f"Brief: {a.get('description', 'No description available')}"
        for a in articles
    ]

    client = Client(TWILIO_SID, TWILIO_AUTH_TOKEN)
    for article in formatted_articles:
        client.messages.create(
            body=article,
            from_=TWILIO_FROM,   # correct param name is from_
            to=TWILIO_TO
        )
