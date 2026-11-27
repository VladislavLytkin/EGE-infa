# Эталонное решение. Вхождения подстрок учитываются с наложением.
s = open("files/task_03.txt").read().strip()
left = ck = cp = 0
mn = float("inf")
for right in range(len(s)):
    if s[right] == "K":
        ck += 1
    if right >= 1 and right - 1 >= left and s[right-1:right+1] == "00":
        cp += 1
    while ck >= 70 and cp >= 95:
        if ck == 70:
            mn = min(mn, right-left+1)
        if s[left] == "K":
            ck -= 1
        if left+1 <= right and s[left:left+2] == "00":
            cp -= 1
        left += 1
print(mn)
