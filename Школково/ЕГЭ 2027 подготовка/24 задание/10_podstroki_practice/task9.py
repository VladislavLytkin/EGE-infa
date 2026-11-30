"""
Текстовый файл `task_09.txt` содержит только буквы: A, C, F, K, R.
Определите длину самой длинной цепочки символов, которая начинается и заканчивается буквой **F**,
а между двумя последовательными буквами **F** содержит не более **3** букв **R**.
Произвольное количество других букв допускается.
"""

from re import finditer

f = open("C:\\Users\\Яна\\OneDrive\\Desktop\\EGE infa\\Школково\\ЕГЭ 2027 подготовка\\24 задание\\10_podstroki_practice\\data\\task_09.txt")
s = f.readline().strip()

pattern = r"(?=(F(?:[^FR]*(?:R[^FR]*){0,3}F)+))"
mx = 0

for i in finditer(pattern, s):
    mx = max(mx, len(i.group(1)))
print(mx)