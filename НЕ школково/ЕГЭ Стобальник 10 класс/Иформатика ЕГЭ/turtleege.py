from turtle import *

tracer(0, 0)
zoom = 5

for i in range(3):
    forward(32 * zoom)
    right(90)
    forward(38 * zoom)
    right(90)

penup()
forward(25 * zoom)
right(90)
forward(21 * zoom)
left(90)

pendown()
for i in range(3):
    forward(29 * zoom)
    right(90)
    back(18 * zoom)
    right(90)

penup()
for x in range(-100, 100):
    for y in range(-100, 100):
        goto(x * zoom, y * zoom)
        dot(3, 'red')

exitonclick()