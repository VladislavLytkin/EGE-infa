from turtle import *

tracer(0)
setheading(90)
m = 10

for i in range(2):
    forward(10 * m)
    right(90)
    forward(18 * m)
    right(90)
penup()
forward(5 * m)
right(90)
forward(7 * m)
left(90)
pendown()

for i in range(2):
    forward(10 * m)
    right(90)
    forward(7 * m)
    right(90)
penup()

for x in range(-50, 50):
    for y in range(-50, 50):
        goto(x * m, y * m)
        dot(5, "red")

done()