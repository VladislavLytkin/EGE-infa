from turtle import *

tracer(0, 0)
speed(0)

zoom = 6

setheading(90)

right(180)
for i in range(9):
    forward(66 * zoom)
    left(90)
    forward(100 * zoom)
    left(90)

penup()
forward(27 * zoom)
left(90)
forward(41 * zoom)
right(90)
pendown()

for i in range(9):
    forward(120 * zoom)
    right(90)
    forward(99 * zoom)
    right(90)

penup()

for x in range(-10, 170):
    for y in range(-80, 90):
        goto(x * zoom, y * zoom)
        dot(2, "red")

update()
exitonclick()