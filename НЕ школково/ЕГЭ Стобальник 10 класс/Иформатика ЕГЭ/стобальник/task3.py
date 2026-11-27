f = open('стобальник/3.txt')
nums = [int(i) for i in f]
min_ = min(nums)
count = 0
abs_ = []
for l, r in zip(nums[0:], nums[1:]):
    l_remainder = l % 33
    r_remainder = r % 33
    if (l_remainder + r_remainder == min_):
        count += 1
        diff = abs(l - r)
        abs_.append(diff)
print(count, max(abs_))