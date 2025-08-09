from turtle import Screen
from player import Player
from car_manager import Cars
import time
from score_board import ScoreBoard
screen = Screen()
screen.tracer(0)
screen.setup(600, 600)
screen.title("Turtle Crossing Game")

cars = Cars()
cars.generate()
for _ in range(8):
    cars.move()

player = Player()
score_board = ScoreBoard()

screen.listen()
screen.onkey(key="Up", fun=player.go)

time_interval = 0
game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()
    cars.move()
    time_interval += 1
    if time_interval % 6 == 0:
        cars.generate()

    if player.ycor() > 280:
        player.reset_position()
        score_board.increase_level()
        cars.increase_speed()

    for car in cars.car_set:
        if player.distance(car) < 20:
            game_is_on = False
            score_board.game_over()

screen.exitonclick()