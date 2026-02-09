# with open("weather_data.csv") as data:
#     weather = data.readlines()
#     print(weather)

# import csv
#
# with open("weather_data.csv") as data_file:
#     data = csv.reader(data_file)
#     temperature = []
#     for row in data:
#         if row[1] != "temp":
#             temperature.append(int (row[1]))
#     print(temperature)

# import pandas
from numpy.ma.extras import average

# data = pandas.read_csv("weather_data.csv")
# print(data['temp'])
# print(type(data))
# data_dict = data["temp"].to_dict()
# print(len(data_dict))
# temp_list = data['temp'].to_list()
# print(temp_list)

# avg=0
# sum =0
# for i in temp_list:
#     avg = avg +i
#     sum +=1
# print(avg/sum)

# average = sum(temp_list)/len(temp_list)
# print(average)

# print(data["temp"].mean())
# print(data["temp"].max())


#Get data in columns

# print(data["condition"])
# print(data.condition)


# Get data in a row

# print(data[data.day == "Monday"])
# print(data[data.temp == data.temp.max()])

# monday = data[data.day == "Monday"]
# print(monday.condition)

# monday_temp = monday.temp # monday.temp[0] also works
# monday_temp_F = monday_temp * 9/5 + 32
# print(monday_temp_F)

# data_dict = {
#     "students": ["Amy","James","Angela"],
#     "scores":[76,56,65]
# }
#
# data = pandas.DataFrame(data_dict)
# data.to_csv("new_data.csv")
# print(data )

import pandas
data = pandas.read_csv("2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv")
grey_squirrels =len(data[data["Primary Fur Color"]== "Gray"])
red_squirrels =len(data[data["Primary Fur Color"]== "Cinnamon"])
black_squirrels =len(data[data["Primary Fur Color"]== "Black"])

data_dict = {
    "Fur Color": ["Gray","Cinnamon","Black"],
    "Count":[grey_squirrels,red_squirrels,black_squirrels]
}
df = pandas.DataFrame(data_dict)
df.to_csv("squirrel_count.csv")