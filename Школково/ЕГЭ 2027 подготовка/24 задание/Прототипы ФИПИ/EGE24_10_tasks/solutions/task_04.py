# Эталонное решение. Вхождения подстрок учитываются с наложением.
s = open("files/task_04.txt").read().strip()
left = ca = cz = 0
mx = 0
for right in range(len(s)):
    if s[right] == "Q":
        left = right+1
        ca = cz = 0
        continue
    if s[right] == "A":
        ca += 1
    if s[right] == "Z":
        cz += 1
    while ca > 50 or cz > 45:
        if s[left] == "A":
            ca -= 1
        if s[left] == "Z":
            cz -= 1
        left += 1
    mx = max(mx, right-left+1)
print(mx)
