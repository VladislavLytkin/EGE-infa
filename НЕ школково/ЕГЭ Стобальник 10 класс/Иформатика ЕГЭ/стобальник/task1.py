f = open('стобальник/1.txt')
nums = [int(i) for i in f]
min_nums = min(nums)
sums = []
count = 0
for l, r in zip(nums[0:], nums[1:]):
    s = l + r
    if l % 30 == min_nums or r % 30 == min_nums:
        count += 1
        sums.append(s)
print(count, min(sums))