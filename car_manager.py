import random
import turtle as t
COLOR_LIST = ["red", "orange", "yellow", "green", "blue", "purple"]


class Cars:
    def __init__(self):
        self.car_speed = 5
        self.car_set = []

    def generate(self,):
        for car in range(random.randint(0, 4)):
            new_car = t.Turtle("square")
            new_car.hideturtle()
            new_car.penup()
            new_car.shapesize(stretch_wid=1, stretch_len=2)
            new_car.color(random.choice(COLOR_LIST))
            new_car.speed(0)
            x_random_position = random.randint(320, 460) + random.randint(20, 100)
            a = random.randint(20, 40)
            y_random_position = random.randint(-210, 210)
            if y_random_position < 0:
                y_random_position -= a
            else:
                y_random_position += a
            new_car.goto(x=x_random_position, y=y_random_position)
            new_car.setheading(180)
            new_car.showturtle()
            self.car_set.append(new_car)

    def increase_speed(self):
        self.car_speed += 10

    def move(self):
        for car in self.car_set:
            car.fd(self.car_speed)


