from turtle import *

tracer(0)
zoom = 10

setheading(90)

for i in range(4):
    forward(5 * zoom)
    right(60)
    forward(8 * zoom)
    right(120)

penup()

for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * zoom, y * zoom)
        dot(5, "red")

exitonclick()