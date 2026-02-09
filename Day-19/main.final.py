from turtle import Turtle, Screen
import random

is_race_on  = False
screen = Screen()
screen.setup(width= 500, height =400)
user_bet = screen.textinput(title='Make a bet', prompt = 'Which turtle will win the race? Enter a color :')
colors =['red','orange','yellow','green','blue','purple']
all_turtles = []
y=-100
for color in colors:
	name = Turtle('turtle')
	name.penup()
	name.color(color)
	name.goto(x=-230, y=y)
	all_turtles.append(name)
	y +=30

if user_bet:
	is_race_on = True

while is_race_on:

	for turtle in all_turtles:
		if turtle.xcor() > 230 :
			is_race_on = False
			winning_color = turtle.pencolor()
			if winning_color == user_bet:
				print(f"You've won! The {winning_color} turtle is the winner")
			else:
				print(f"You've lost! The {winning_color} turtle is the winner")

		random_distance = random.randint(0,10)
		turtle.forward(random_distance)


screen.exitonclick()