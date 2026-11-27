# Эталонное решение. Вхождения подстрок учитываются с наложением.
s = open("files/task_05.txt").read().strip()
left = cr = cp = 0
mx = 0
for right in range(len(s)):
    if s[right] == "R":
        cr += 1
    if right >= 2 and right - 2 >= left and s[right-2:right+1] == "010":
        cp += 1
    while cp > 60 or cr > 65:
        if s[left] == "R":
            cr -= 1
        if left+2 <= right and s[left:left+3] == "010":
            cp -= 1
        left += 1
    if cp == 60:
        mx = max(mx, right-left+1)
print(mx)
