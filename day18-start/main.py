from turtle import Turtle,Screen,colormode
import random

timmy_the_turtle = Turtle()

#changing shape and colour
timmy_the_turtle.shape("turtle")
timmy_the_turtle.color("green")
#
#Drawing A Square
# for _ in range (4):
# 	timmy_the_turtle.forward(100)
# 	timmy_the_turtle.right(90)

# dashed lines
# for _ in range(100):
# 	timmy_the_turtle.forward(20)
# 	timmy_the_turtle.color("white")
# 	timmy_the_turtle.forward(10)
# 	timmy_the_turtle.color("green")

#2nd way

# for _ in range(100):
# 	timmy_the_turtle.forward(10)
# 	timmy_the_turtle.penup()
# 	timmy_the_turtle.forward(10)
# 	timmy_the_turtle.pendown()
#


#########################################################################
#########################################################################
########################################################################
########################################################################  drawing triangle,square,pentagon,hexagon,heptagon,
tim = Turtle()
tim.colormode(255)

def random_color():
	r =random.randint(0,255)
	g =random.randint(0,255)
	b = random.randint(0,255)
	color = (r,g,b)
	return color

# color_pallete =[ "aquamarine","medium sea green","ghost white","medium orchid","deep pink","salmon","medium purple","medium slate blue","dark magenta","light coral","CornflowerBlue", "DarkOrchid", "IndianRed", "DeepSkyBlue", "LightSeaGreen", "wheat", "SlateGray", "SeaGreen"]

# def draw_shapes(num_sides):
# 	angle = 360 / num_sides
# 	for _ in range(num_sides):
# 		tim.forward(100)
# 		tim.right(angle)
#
#
# for _ in range(3,11):
# 	tim.color(random.choices(color_pallete))
# 	draw_shapes(_)

########################################################################################
########################################################################################
########################################################################################
######################################################################################## random walk

dir_actions =[0,90,180,270]
tim.pensize(10)
tim.forward(20)
tim.speed('fastest')
for _ in range (200):
	tim.color(random_color())
	tim.forward(30)
	tim.setheading(random.choice(dir_actions))

screen = Screen()
screen.exitonclick()

