from turtle import Screen, Turtle
import time
screen = Screen()
screen.setup(width=600,height=680)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0) #  turn of tracer to turn off animation


starting_positions = [(0,0), (-20,0), (-40,0)]

segments = []
for position in starting_positions:
    new_segment = Turtle("square")
    new_segment.color("white")
    new_segment.penup() # to remove white line
    new_segment.goto(position)
    segments.append(new_segment)

game_is_on = True

while game_is_on:
    screen.update()
    time.sleep(0.1)

    for seg_num in range(len(segments)-1,0,-1 ):
        new_x = segments[seg_num -1].xcor()  # 3rd pos -> 2nd pos -> 1st pos and 1st goes 20 forward
        new_y = segments[seg_num -1].ycor()
        segments[seg_num].goto(new_x,new_y)


    segments[0].forward(20)
    segments[0].left(20)



screen.exitonclick()