from turtle import *

tracer(0, 0)
zoom = 10

setheading(90)
right(90)

for i in range(5):
    forward(10 * zoom)
    right(144)

penup()

for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * zoom, y * zoom)
        dot(5, "red")

exitonclick()