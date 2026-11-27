# Эталонное решение. Вхождения подстрок учитываются с наложением.
s = open("files/task_02.txt").read().strip()
left = cx = cp = 0
mn = float("inf")
for right in range(len(s)):
    if s[right] == "X":
        cx += 1
    if right >= 3 and right - 3 >= left and s[right-3:right+1] == "ABAB":
        cp += 1
    while cp >= 75:
        if cx <= 6:
            mn = min(mn, right-left+1)
        if s[left] == "X":
            cx -= 1
        if left+3 <= right and s[left:left+4] == "ABAB":
            cp -= 1
        left += 1
print(mn)
