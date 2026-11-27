# Эталонное решение. Вхождения подстрок учитываются с наложением.
s = open("files/task_07.txt").read().strip()
left = ce = cp = 0
mn = float("inf")
for right in range(len(s)):
    if s[right] == "P":
        left = right+1
        ce = cp = 0
        continue
    if s[right] in "02468":
        ce += 1
    if right >= 2 and right - 2 >= left and s[right-2:right+1] == "ABA":
        cp += 1
    while ce >= 260 and cp >= 150:
        mn = min(mn, right-left+1)
        if s[left] in "02468":
            ce -= 1
        if left+2 <= right and s[left:left+3] == "ABA":
            cp -= 1
        left += 1
print(mn)
