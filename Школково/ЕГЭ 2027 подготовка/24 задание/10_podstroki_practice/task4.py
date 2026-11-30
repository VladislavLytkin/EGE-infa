"""
Текстовый файл `task_04.txt` содержит только буквы: A, D, F, M, N.
Определите длину самой длинной цепочки символов, которая начинается и заканчивается буквой **M**,
а между двумя последовательными буквами **M** содержит не более **3** букв **F**.
Произвольное количество других букв допускается.
"""

from re import finditer

f = open("C:\\Users\\Яна\\OneDrive\\Desktop\\EGE infa\\Школково\\ЕГЭ 2027 подготовка\\24 задание\\10_podstroki_practice\\data\\task_04.txt")
s = f.readline().strip()

pattern = r"(?=(M(?:[^MF]*(?:F[^MF]*){0,3}M)+))"
mx = 0

for i in finditer(pattern, s):
    mx = max(mx, len(i.group(1)))
print(mx)