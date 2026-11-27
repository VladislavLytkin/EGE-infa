# Эталонное решение. Вхождения подстрок учитываются с наложением.
s = open("files/task_10.txt").read().strip()
left = co = cp = cz = 0
mn = float("inf")
for right in range(len(s)):
    if s[right] in "13579":
        co += 1
    if s[right] == "Z":
        cz += 1
    if right >= 2 and right - 2 >= left and s[right-2:right+1] == "121":
        cp += 1
    while co >= 125 and cp >= 60:
        if co == 125 and cz == 0:
            mn = min(mn, right-left+1)
        if s[left] in "13579":
            co -= 1
        if s[left] == "Z":
            cz -= 1
        if left+2 <= right and s[left:left+3] == "121":
            cp -= 1
        left += 1
print(mn)
