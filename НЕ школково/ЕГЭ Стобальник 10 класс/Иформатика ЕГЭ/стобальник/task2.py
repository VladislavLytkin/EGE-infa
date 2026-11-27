f = open('стобальник/2.txt')
nums = [int(i) for i in f]
ends_250 = [i for i in nums if str(i).endswith('250')]
min_ = min(ends_250)
sums = []
count = 0

for l, m, r in zip(nums[0:], nums[1:], nums[2:]):
    if (l % 2 == 0 and m % 2 == 0 and r % 2 == 0) and ((l + m + r) > min_):
        count += 1
        s = l + m + r
        sums.append(s)
print(count, max(sums))