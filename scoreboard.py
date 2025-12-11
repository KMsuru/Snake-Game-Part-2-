from turtle import Turtle
ALIGNMENT = "center"
FONT = "courier", 12, "normal"


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        with open("data") as data:
            self.high_score = int(data.read())
        self.color("white")
        self.penup()
        self.goto(0,280)
        self.hideturtle()
        self.updatescore()

    def updatescore(self):
        self.clear()
        self.write(f"Score:{self.score}  High Score:{self.high_score}", align = ALIGNMENT, font = FONT)

    def reset(self):
        if self.score > self.high_score:
            self.high_score = self.score
            with open("data", mode= "w") as data:
                data.write(f"{self.high_score}")

        self.score = 0
        self.updatescore()

    def increase_score(self):
        self.score += 1
        self.updatescore()