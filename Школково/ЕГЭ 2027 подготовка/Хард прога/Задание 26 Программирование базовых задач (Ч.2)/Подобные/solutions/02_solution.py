from collections import defaultdict
from pathlib import Path

f = open(Path(__file__).resolve().parent.parent / 'data' / '02_seats_four.txt', encoding='utf-8')
n = int(f.readline())
d = defaultdict(set)
for _ in range(n):
    row, place = map(int, f.readline().split())
    d[row].add(place)
f.close()

for row in sorted(d, reverse=False):
    a = sorted(d[row])
    ans = []
    for i in range(len(a) - 1):
        if a[i + 1] - a[i] == 5:
            ans.append(a[i] + 4)
    if ans:
        print(row, max(ans))
        break
