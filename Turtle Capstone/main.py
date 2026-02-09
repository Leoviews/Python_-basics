import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard




screen = Screen()
screen.setup(width=600,height=600)
screen.title("Turtle Capstone")
screen.tracer(0) # disable automatic screen update  #stop updates

player = Player()
car_manager = CarManager()
scoreboard = Scoreboard()



screen.listen()

screen.onkey(player.go_up,"Up") # if I use player.go_up() if won't work
                                    #it will until the line executes

game_is_on = True
while game_is_on:
    time.sleep(0.1) # pauses execution of loop by 0.1 sec #slows down loop
    screen.update() # manually updates screen after each loop iteration # refreshes screen manually

    car_manager.create_car()
    car_manager.move_cars()

    # detects collision
    for car in car_manager.all_cars:
        if car.distance(player) <20:
            game_is_on = False
            scoreboard.game_over()

    #detects successful crossing
    if player.is_at_finish_line():
        player.go_to_start()
        car_manager.level_up()
        scoreboard.increase_level()


screen.exitonclick()