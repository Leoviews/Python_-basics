import smtplib

my_email= "lainexperimentno1@gmail.com"
password="wbuudtnmwqrkspwn"

connection= smtplib.SMTP("smtp.gmail.com")
connection.starttls()
connection.login(user=my_email,password=password)

connection.sendmail(from_addr=my_email,to_addrs="tejasdescendentofsun@gmail.com",msg="Hello")

import datetime as dt

now=dt.datetime.now()
year=now.year
month=now.month
day_of_week=now.weekday()
print(type(year))

date_of_birth = dt.datetime(year=2001,month=11,day=26,hour=4)
print(date_of_birth)