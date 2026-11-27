f = open('стобальник/27,04,2026/2.txt')
lines = [[int(i) for i in line.split()] for line in f]
count = 0

for line in lines:
    line.sort()
    min_ = line[0]
    max_ = line[-1]
    
    sum_squares_others = line[1]**2 + line[2]**2 + line[3]**2
    
    if (max_ + min_)**2 > sum_squares_others:
        count += 1

print(count)