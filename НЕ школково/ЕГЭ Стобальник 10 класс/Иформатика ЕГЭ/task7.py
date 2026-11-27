def seventh(n: int):
    st = ''
    while n > 0:
        st = st + str(n % 7)
        n = n // 7
    return st[::-1]
num = seventh(7 ** 170 + 7 ** 100)
zeros = num.count('0')
print(zeros)

print(seventh(2030))

dick = {}
for x in range(1, 2031):
    num = seventh(x)
    exact_num = seventh(7 ** 170 + 7 ** 100 - x)
    dick[x] = exact_num.count('0')
print(dick)