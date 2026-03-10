from turtle import Turtle,Screen
import random
import secrets

tom = Turtle()
tom.shape("classic")

run = [5,8,8,10,20,25,250,36,214,21,52]
def fd():
    tom.forward(random.randint(1,50))
def rt():
    tom.right(random.choice([0,90,180,360,-90]))

go = [fd,rt]
tom.speed("fastest")
while True:
    s = ""
    x = 0
    while x < 6:
        s += secrets.choice("0123456789ABCDEF")
        x += 1
    tom.pensize("15")
    tom.color(f"#{s}")
    random.choice(go)()

screen = Screen()
screen.exitonclick()

