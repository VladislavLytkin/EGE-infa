"""
Текстовый файл `task_10.txt` содержит только буквы: D, M, O, P, S.
Определите длину самой длинной цепочки символов, которая начинается и заканчивается буквой **P**,
а между двумя последовательными буквами **P** содержит не более **1** букв **O**.
Произвольное количество других букв допускается.
"""

from re import finditer

f = open("C:\\Users\\Яна\\OneDrive\\Desktop\\EGE infa\\Школково\\ЕГЭ 2027 подготовка\\24 задание\\10_podstroki_practice\\data\\task_10.txt")
s = f.readline().strip()

pattern = r"(?=(P(?:[^PO]*(?:O[^PO]*){0,1}P)+))"
mx = 0

for i in finditer(pattern, s):
    mx = max(mx, len(i.group(1)))
print(mx)