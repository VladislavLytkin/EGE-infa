from turtle import *

tracer(0, 0)
zoom = 10

for i in range(4):
    forward(4 * zoom)
    right(90)
    forward(8 * zoom)
    right(90)

penup()

for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * zoom, y * zoom)
        dot(5, "red")

exitonclick()