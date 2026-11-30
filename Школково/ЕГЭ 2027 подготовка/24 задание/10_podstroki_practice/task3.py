"""
Текстовый файл `task_03.txt` содержит только буквы: B, C, G, H, L.
Определите длину самой длинной цепочки символов, которая начинается и заканчивается буквой **G**,
а между двумя последовательными буквами **G** содержит не более **0** букв **C**.
Произвольное количество других букв допускается.
"""

from re import finditer

f = open("C:\\Users\\Яна\\OneDrive\\Desktop\\EGE infa\\Школково\\ЕГЭ 2027 подготовка\\24 задание\\10_podstroki_practice\\data\\task_03.txt")
s = f.readline().strip()

pattern = r"(?=(G(?:[^GC]*(?:C[^GC]*){0}G)+))"
mx = 0

for i in finditer(pattern, s):
    mx = max(mx, len(i.group(1)))

print(mx)