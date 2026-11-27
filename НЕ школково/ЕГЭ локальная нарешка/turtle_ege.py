from turtle import *

zoom = 8
tracer(0)

for i in range(2):
    forward(10 * zoom)
    right(90)
    forward(20 * zoom)
    right(90)

penup()
back(15 * zoom)
right(90)
forward(3 * zoom)
left(90)
pendown()

for i in range(2):
    forward(30 * zoom)
    right(90)
    forward(40 * zoom)
    right(90)

penup()

for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * zoom, y * zoom)
        dot(5, "red")

exitonclick()