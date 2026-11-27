"""
Текстовый файл содержит цифры 0–9 и заглавные латинские буквы.
Найдите максимальную длину непрерывного фрагмента, который заканчивается на 3142, содержит ровно 36 вхождений подстроки 3142 и не менее 95 букв K.
В ответе укажите количество символов.
"""

f = open("C:\\Users\\Яна\\OneDrive\\Desktop\\EGE infa\\Школково\\ЕГЭ 2027 подготовка\\Конкретно ФИПИ подобные прототипы\\Прототипы ФИПИ 24\\FIPI24_15_prototypes_partial\\24_practice_3\\24_01.txt")
s = f.readline().strip()

left = mx = c3142 = ck = 0

for right in range(len(s)):
    if right >= 3 and s[right-3:right+1] == "3142":
        c3142 += 1
    if s[right] == "K":
        ck += 1
    while c3142 > 36:
        if s[left:left+4] == "3142":
            c3142 -= 1
        if s[left] == "K":
            ck -= 1
        left += 1
    if c3142 == 36 and ck >= 95:
        if s[right-3:right+1] == "3142":
            mx = max(mx, right - left + 1)
print(mx)

"""
Текстовый файл содержит цифры 0–9 и заглавные латинские буквы.
Найдите максимальную длину непрерывного фрагмента, который начинается с 1703, содержит ровно 42 вхождения подстроки 1703 и не менее 110 букв M.
В ответе укажите количество символов.
"""

f = open("C:\\Users\\Яна\\OneDrive\\Desktop\\EGE infa\\Школково\\ЕГЭ 2027 подготовка\\Конкретно ФИПИ подобные прототипы\\Прототипы ФИПИ 24\\FIPI24_15_prototypes_partial\\24_practice_3\\24_02.txt")
s = f.readline().strip()

left = c1703 = cm = mx = 0

for right in range(len(s)):

    if s[right] == "M":
        cm += 1

    if right >= 3 and s[right-3:right+1] == "1703":
        c1703 += 1

    while c1703 > 42 or (c1703 > 0 and s[left:left+4] != "1703"):

        if s[left] == "M":
            cm -= 1

        if s[left:left+4] == "1703":
            c1703 -= 1

        left += 1

    if c1703 == 42 and cm >= 110:
        mx = max(mx, right - left + 1)

print(mx)

"""
Текстовый файл содержит цифры 0–9 и заглавные латинские буквы.
Найдите максимальную длину непрерывного фрагмента, который заканчивается на 8081, содержит ровно 28 вхождений подстроки 8081 и ровно 75 букв T.
В ответе укажите количество символов.
"""

f = open("C:\\Users\\Яна\\OneDrive\\Desktop\\EGE infa\\Школково\\ЕГЭ 2027 подготовка\\Конкретно ФИПИ подобные прототипы\\Прототипы ФИПИ 24\\FIPI24_15_prototypes_partial\\24_practice_3\\24_03.txt")
s = f.readline().strip()

left = mx = c8081 = ct = 0

for right in range(len(s)):
    if right >= 3 and s[right-3:right+1] == "8081":
        c8081 += 1

    if s[right] == "T":
        ct += 1

    while c8081 > 28 or ct > 75:
        if s[left:left+4] == "8081":
            c8081 -= 1

        if s[left] == "T":
            ct -= 1

        left += 1

    if c8081 == 28 and ct == 75:
        if s[right-3:right+1] == "8081":
            mx = max(mx, right - left + 1)

print(mx)