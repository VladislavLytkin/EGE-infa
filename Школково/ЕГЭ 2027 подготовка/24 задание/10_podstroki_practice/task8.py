"""
Текстовый файл `task_08.txt` содержит только буквы: A, B, E, L, T.
Определите длину самой длинной цепочки символов, которая начинается и заканчивается буквой **E**,
а между двумя последовательными буквами **E** содержит не более **2** букв **B**.
Произвольное количество других букв допускается.
"""

from re import finditer

f = open("C:\\Users\\Яна\\OneDrive\\Desktop\\EGE infa\\Школково\\ЕГЭ 2027 подготовка\\24 задание\\10_podstroki_practice\\data\\task_08.txt")
s = f.readline().strip()

pattern = r"(?=(E(?:[^EB]*(?:B[^EB]*){0,2}E)+))"
mx = 0

for i in finditer(pattern, s):
    mx = max(mx, len(i.group(1)))
print(mx)