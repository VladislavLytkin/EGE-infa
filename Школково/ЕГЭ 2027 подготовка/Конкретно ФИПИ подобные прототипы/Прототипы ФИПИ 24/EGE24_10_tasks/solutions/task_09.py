# Эталонное решение. Вхождения подстрок учитываются с наложением.
s = open("files/task_09.txt").read().strip()
left = cv = cp = 0
mn = float("inf")
for right in range(len(s)):
    if s[right] in "AEIOU":
        cv += 1
    if right >= 1 and right - 1 >= left and s[right-1:right+1] == "TT":
        cp += 1
    while cp >= 65 and cv >= 140:
        if cp == 65:
            mn = min(mn, right-left+1)
        if s[left] in "AEIOU":
            cv -= 1
        if left+1 <= right and s[left:left+2] == "TT":
            cp -= 1
        left += 1
print(mn)
