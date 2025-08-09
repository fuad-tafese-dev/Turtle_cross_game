from turtle import Turtle


class ScoreBoard(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.penup()
        self.level = 1
        self.goto(x=-280, y=250)
        self.update_level()

    def update_level(self):
        self.clear()
        self.write(arg=f"leve : {self.level}", align="left", font=("Courier", 24, "normal"))

    def increase_level(self):
        self.level += 1
        self.update_level()

    def game_over(self):
        self.goto(x=-80, y=0)
        self.write(arg=f"Game Over", align="left", font=("Courier", 24, "normal"))


