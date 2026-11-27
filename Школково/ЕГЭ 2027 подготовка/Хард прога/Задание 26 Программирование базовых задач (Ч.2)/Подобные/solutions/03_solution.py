from collections import defaultdict
from pathlib import Path

f = open(Path(__file__).resolve().parent.parent / 'data' / '03_trees_20m.txt', encoding='utf-8')
n = int(f.readline())
d = defaultdict(set)
for _ in range(n):
    row, place = map(int, f.readline().split())
    d[row].add(place)
f.close()

total = 0
mx = -1
ans_row = 0

for row in sorted(d, reverse=False):
    a = sorted(d[row])
    lonely = []
    for i in range(len(a)):
        left = i > 0 and a[i] - a[i - 1] <= 2
        right = i + 1 < len(a) and a[i + 1] - a[i] <= 2
        if not left and not right:
            lonely.append(a[i])

    cnt = 0
    i = 0
    while i < len(lonely):
        if i + 1 < len(lonely) and lonely[i + 1] - lonely[i] <= 4:
            i += 2
        else:
            i += 1
        cnt += 1

    total += cnt
    if cnt > mx:
        mx = cnt
        ans_row = row

print(total, ans_row)
