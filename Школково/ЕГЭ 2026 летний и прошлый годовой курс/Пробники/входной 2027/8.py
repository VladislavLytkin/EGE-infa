from turtle import *

setheading(90)
tracer(0, 0)
zoom = 10

for i in range(4):
    forward(12 * zoom)
    left(270)
penup()
for i in range(3):
    forward(1 * zoom)
    left(270)
    forward(1 * zoom)
    right(270)
pendown()
for i in range(2):
    forward(8 * zoom)
    left(270)
    forward(12 * zoom)
    left(270)
penup()
for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * zoom, y * zoom)
        dot(5, "red")

update()
done()