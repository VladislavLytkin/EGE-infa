from pathlib import Path

path = Path(__file__).with_name("27_B_2__4uxf3.txt")
with path.open(encoding="utf-8") as f:
    f.readline()
    a = [list(map(float, i.replace(",", ".").split())) for i in f]
clusters = [[], [], []]

for i in a:
    x, y = i
    if x < -40:
        clusters[0].append(i)
    if -20 < x < 0:
        clusters[1].append(i)
    if 20 < x < 40:
        clusters[2].append(i)

from turtle import *
m = 5
tracer(0)
penup()
for i in clusters[2]:
    x, y = i
    goto(x * m, y * m)
    dot(3, "red")
done()
