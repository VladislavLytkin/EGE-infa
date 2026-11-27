# Эталонное решение. Вхождения подстрок учитываются с наложением.
s = open("files/task_01.txt").read().strip()
left = cw = cp = 0
mn = float("inf")
for right in range(len(s)):
    if s[right] == "W":
        cw += 1
    if right >= 3 and right - 3 >= left and s[right-3:right+1] == "2025":
        cp += 1
    while cw >= 65 and cp >= 85:
        if cw == 65:
            mn = min(mn, right-left+1)
        if s[left] == "W":
            cw -= 1
        if left+3 <= right and s[left:left+4] == "2025":
            cp -= 1
        left += 1
print(mn)
