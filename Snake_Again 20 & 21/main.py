from turtle import Screen
from snake import Snake
from food import Food
from scoreboard import Scoreboard
import time
screen = Screen()
screen.setup(width=600,height=680)
screen.bgcolor("black")
screen.title("My Snake Game")
screen.tracer(0) #  turn of tracer to turn off animation


snake = Snake()
food = Food()
scoreboard = Scoreboard()


screen.listen()
screen.onkey(snake.up,"Up")
screen.onkey(snake.down,"Down")
screen.onkey(snake.left,"Left")
screen.onkey(snake.right,"Right")


game_is_on = True

while game_is_on:
    screen.update()  #TO REFRESH THE SCREEN
    time.sleep(0.1)
    snake.move()

    #detects collision with the food
    if snake.head.distance(food) <15: #food size is 10/10
        food.refresh()
        snake.extend()
        scoreboard.increase_score()

    #detects collison with the wall
    if snake.head.xcor()>280 or snake.head.xcor()<-280 or snake.head.ycor()>280 or snake.head.ycor()<-280:
        game_is_on = False
        scoreboard.game_over()

    #detect collision with the wall

    for segment in snake.segments[1:]:

        if snake.head.distance(segment)<10:
            game_is_on = False
            Scoreboard.game_over()
screen.exitonclick()