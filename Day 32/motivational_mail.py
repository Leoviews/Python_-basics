import datetime as dt
import random
import smtplib

my_email= "lainexperimentno1@gmail.com"
password="wbuudtnmwqrkspwn"


now = dt.datetime.now()
weekday=now.weekday()

if weekday==2:
    with open("quotes.txt") as quote:
        lines= quote.readlines()
        quotes = [line.strip() for line in lines]

        q8=random.choice(quotes)
        print(q8)


    with smtplib.SMTP("smtp.gmail.com") as connection:
        connection.starttls()
        connection.login(user=my_email,password=password)


        connection.sendmail(from_addr=my_email,
                            to_addrs=my_email,
                            msg=f"Subject: Monday Motivation\n\n{q8}")