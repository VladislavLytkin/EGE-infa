"""
Текстовый файл `task_01.txt` содержит только буквы: A, B, D, F, O.
Определите длину самой длинной цепочки символов, которая начинается и заканчивается буквой **D**,
а между двумя последовательными буквами **D** содержит не более **2** букв **O**.
Произвольное количество других букв допускается.
"""

from re import finditer

f = open("C:\\Users\\Яна\\OneDrive\\Desktop\\EGE infa\\Школково\\ЕГЭ 2027 подготовка\\24 задание\\10_podstroki_practice\\data\\task_01.txt")
s = f.readline().strip()

pattern = r"(?=(D(?:[^DO]*(?:O[^DO]*){0,2}D)+))"
mx = 0

for i in finditer(pattern, s):
    mx = max(mx, len(i.group(1)))
print(mx)