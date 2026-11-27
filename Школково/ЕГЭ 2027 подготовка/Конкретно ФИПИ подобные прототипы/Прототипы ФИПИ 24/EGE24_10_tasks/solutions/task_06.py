# Эталонное решение. Вхождения подстрок учитываются с наложением.
s = open("files/task_06.txt").read().strip()
left = cxy = cyz = 0
mn = float("inf")
for right in range(len(s)):
    if right >= 1 and right - 1 >= left:
        if s[right-1:right+1] == "XY":
            cxy += 1
        if s[right-1:right+1] == "YZ":
            cyz += 1
    while cxy >= 70 and cyz >= 65:
        mn = min(mn, right-left+1)
        if left+1 <= right:
            if s[left:left+2] == "XY":
                cxy -= 1
            if s[left:left+2] == "YZ":
                cyz -= 1
        left += 1
print(mn)
