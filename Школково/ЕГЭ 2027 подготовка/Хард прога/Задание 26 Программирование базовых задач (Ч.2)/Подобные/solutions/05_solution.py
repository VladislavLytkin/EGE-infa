from pathlib import Path

f = open(Path(__file__).resolve().parent.parent / 'data' / '05_boxes_gap9.txt', encoding='utf-8')
n = int(f.readline())
a = [int(f.readline()) for _ in range(n)]
f.close()

a.sort(reverse=True)
count = 1
last = a[0]
for x in a[1:]:
    if last - x >= 9:
        count += 1
        last = x
print(count, last)
