from turtle import *

tracer(0, 0)
zoom = 5

for i in range(6):
    forward(71 * zoom)
    right(90)
    forward(73 * zoom)
    right(90)

penup()

forward(18 * zoom)
right(90)
forward(22 * zoom)
left(90)

pendown()

for i in range(6):
    forward(45 * zoom)
    right(90)
    forward(58 * zoom)
    right(90)

penup()

for x in range(-100, 100):
    for y in range(-100, 100):
        goto(x * zoom, y * zoom)
        dot(5, "red")

exitonclick()