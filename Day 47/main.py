

import requests
from bs4 import BeautifulSoup
import smtplib

#add os and dotenv modules
import os
from dotenv import load_dotenv

#load environment variables from .env file
load_dotenv()

from pyexpat.errors import messages

# URL="https://appbrewery.github.io/instant_pot/"

URL="https://www.amazon.com/Instant-Pot-Plus-Programmable-Sterilizer/dp/B075CYMYK6"

#full header
# header = {
#     "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
#     "Accept-Encoding": "gzip, deflate, br, zstd",
#     "Accept-Language": "en-GB,de;q=0.8,fr;q=0.6,en;q=0.4,ja;q=0.2",
#     "Dnt": "1",
#     "Priority": "u=1",
#     "Sec-Fetch-Dest": "document",
#     "Sec-Fetch-Mode": "navigate",
#     "Sec-Fetch-Site": "none",
#     "Sec-Fetch-User": "?1",
#     "Sec-Gpc": "1",
#     "Upgrade-Insecure-Requests": "1",
#     "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10.15; rv:126.0) Gecko/20100101 Firefox/126.0",
#
#
# }

#minimal header
header = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.125 Safari/537.36",
    "Accept-Language": "en-GB,en-US;q=0.9,en;q=0.8"
}

response= requests.get(URL,headers=header)
response.raise_for_status()
data=response.text


soup=BeautifulSoup(data,"html.parser")

print(soup.prettify())

price= soup.find(class_="a-offscreen").getText()

price_without_currency=price.split("$")[1]

price_float= float(price_without_currency)


############################Sending Email###############################

#product name
title=soup.find(id="productTitle").get_text().strip()


BUY_PRICE = 100

if price_float < BUY_PRICE:
    message = f"{title} is on sale for {price}"

    with smtplib.SMTP(os.environ["SMTP_ADDRESS"],port=587) as connection:
        connection.starttls()
        result= connection.login(os.environ["EMAIL_ADDRESS"],os.environ["EMAIL_PASSWORD"])
        connection.sendmail(
            from_addr=os.environ["FROM_"],
            to_addrs=os.environ["TO_"],
            msg=f"subject:Amazon Price Alert!\n\n{message}\n{URL}".encode("utf-8")
        )
