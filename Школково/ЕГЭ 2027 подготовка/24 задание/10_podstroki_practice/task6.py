"""
Текстовый файл `task_06.txt` содержит только буквы: A, E, I, O, U.
Определите длину самой длинной цепочки символов, которая начинается и заканчивается буквой **A**,
а между двумя последовательными буквами **A** содержит не более **2** букв **O**.
Произвольное количество других букв допускается.
"""

from re import finditer

f = open("C:\\Users\\Яна\\OneDrive\\Desktop\\EGE infa\\Школково\\ЕГЭ 2027 подготовка\\24 задание\\10_podstroki_practice\\data\\task_06.txt")
s = f.readline().strip()

pattern = r"(?=(A(?:[^AO]*(?:O[^AO]*){0,2}A)+))"
mx = 0

for i in finditer(pattern, s):
    mx = max(mx, len(i.group(1)))
print(mx)