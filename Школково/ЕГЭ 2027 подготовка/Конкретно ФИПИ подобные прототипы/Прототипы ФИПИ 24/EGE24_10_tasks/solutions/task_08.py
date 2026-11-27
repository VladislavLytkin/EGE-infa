# Эталонное решение. Вхождения подстрок учитываются с наложением.
s = open("files/task_08.txt").read().strip()
left = cw = cp = 0
mx = 0
for right in range(len(s)):
    if s[right] == "0":
        left = right+1
        cw = cp = 0
        continue
    if s[right] == "W":
        cw += 1
    if right >= 2 and right - 2 >= left and s[right-2:right+1] == "XYZ":
        cp += 1
    while cw > 80 or cp > 42:
        if s[left] == "W":
            cw -= 1
        if left+2 <= right and s[left:left+3] == "XYZ":
            cp -= 1
        left += 1
    if cw == 80:
        mx = max(mx, right-left+1)
print(mx)
