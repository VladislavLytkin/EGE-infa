import pandas as pd
from collections import defaultdict
import sys

sys.setrecursionlimit(10**7)

# ===== 1. Читаем файл =====
file_path = "ДЗ_7.ods"
df = pd.read_excel(file_path, engine="odf")

time = {}
deps = defaultdict(list)

for _, row in df.iterrows():
    process_id = int(row[0])
    duration = int(row[1])
    dependency = row[2]

    time[process_id] = duration

    if pd.isna(dependency) or dependency == 0:
        deps[process_id] = []
    else:
        deps[process_id] = list(map(int, str(dependency).split(";")))

# ===== 2. DFS для вычисления времени начала =====
start = {}
finish = {}

def dfs(v):
    if v in finish:
        return finish[v]

    if not deps[v]:
        start[v] = 1   # начинаются с 1 мс
    else:
        max_finish = 0
        for u in deps[v]:
            max_finish = max(max_finish, dfs(u))
        start[v] = max_finish + 1

    finish[v] = start[v] + time[v] - 1
    return finish[v]

# считаем для всех
for v in time:
    dfs(v)

# ===== 3. считаем процессы в момент T = 15 =====
T = 15
count = 0

for v in time:
    if start[v] <= T <= finish[v]:
        count += 1

print("Количество процессов в 15 мс:", count)
