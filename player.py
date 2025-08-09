from turtle import Turtle


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.shape("turtle")
        self.setheading(90)
        self.goto(x=0, y=-280)
        self.showturtle()

    def go(self):
        self.fd(10)

    def reset_position(self):
        self.goto(x=0, y=-280)
