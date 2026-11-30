"""
Текстовый файл `task_07.txt` содержит только буквы: C, F, G, R, S.
Определите длину самой длинной цепочки символов, которая начинается и заканчивается буквой **R**,
а между двумя последовательными буквами **R** содержит не более **1** букв **G**.
Произвольное количество других букв допускается.
"""

from re import finditer

f = open("C:\\Users\\Яна\\OneDrive\\Desktop\\EGE infa\\Школково\\ЕГЭ 2027 подготовка\\24 задание\\10_podstroki_practice\\data\\task_07.txt")
s = f.readline().strip()

pattern = r"(?=(R(?:[^RG]*(?:G[^RG]*){0,1}R)+))"
mx = 0

for i in finditer(pattern, s):
    mx = max(mx, len(i.group(1)))

print(mx)