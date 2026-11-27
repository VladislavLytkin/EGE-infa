from pathlib import Path

path = Path(__file__).with_name("27_2_B__51u9i.txt")
with path.open(encoding="utf-8") as f:
    f.readline()
    a = [list(map(float, i.replace(",", ".").split())) for i in f]
clusters = [[], [], []]

for i in a:
    x, y = i
    if x > 3.5:
        clusters[0].append(i)
    elif 0.5 < y < 6 and -1.5 < x < 3.5:
        clusters[1].append(i)
    elif (x + 6) / 4 > (y + 4) / 3 and x < 0.25:
        clusters[2].append(i)
    else:
        clusters[3].append(i)


from turtle import *
tracer(0)
m = 5
penup()
for i in clusters[3]:
    x, y = i
    goto(x * m, y * m)
    dot(5)
done()