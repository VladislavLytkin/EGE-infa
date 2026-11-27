from turtle import *

tracer(0, 0)
zoom = 5

for i in range(7):
    forward(83 * zoom)
    right(90)
    forward(49 * zoom)
    right(90)

penup()
forward(47 * zoom)
right(90)
forward(19 * zoom)
left(90)
pendown()
for i in range(5):
    forward(64 * zoom)
    left(90)
    forward(35 * zoom)
    left(90)

penup()
for x in range(-100, 100):
    for y in range(-100, 100):
        goto(x * zoom, y * zoom)
        dot(3, 'red')

exitonclick()