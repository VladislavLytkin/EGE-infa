# Чтение данных
with open("17.txt") as f:
    nums = [int(x) for x in f]

mn1 = mn2 = float("inf")

for x in nums:
    if x < mn1:
        mn2 = mn1
        mn1 = x
    elif mn1 < x < mn2:
        mn2 = x

second_min = mn2

count = 0
min_prod = float("inf")

for i in range(len(nums) - 1):
    a, b = nums[i], nums[i + 1]

    if (a % 23 == second_min) or (b % 23 == second_min):
        count += 1
        min_prod = min(min_prod, a * b)

print(count, min_prod)
