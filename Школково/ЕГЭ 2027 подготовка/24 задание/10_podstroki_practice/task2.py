"""
кстовый файл `task_02.txt` содержит только буквы: A, B, C, K, M.
Определите длину самой длинной цепочки символов, которая начинается и заканчивается буквой **K**,
а между двумя последовательными буквами **K** содержит не более **1** букв **A**.
Произвольное количество других букв допускается.
"""

from re import finditer

f = open("C:\\Users\\Яна\\OneDrive\\Desktop\\EGE infa\\Школково\\ЕГЭ 2027 подготовка\\24 задание\\10_podstroki_practice\\data\\task_02.txt")
s = f.readline().strip()

pattern = r"(?=(K(?:[^KA]*(?:A[^KA]*){0,1}K)+))"
mx = 0

for i in finditer(pattern, s):
    mx = max(mx, len(i.group(1)))

print(mx)