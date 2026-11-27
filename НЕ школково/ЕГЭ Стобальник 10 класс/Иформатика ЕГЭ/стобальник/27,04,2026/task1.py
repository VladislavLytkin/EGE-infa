f = open('стобальник/27,04,2026/1.txt')
lines = [[int(i) for i in line.split()] for line in f]
count = 0

for line in lines:
    max_val = max(line)
    sum_others = sum(line) - max_val
    
    if max_val < sum_others:
        if (line[0] + line[1] == line[2] + line[3]) or \
           (line[0] + line[2] == line[1] + line[3]) or \
           (line[0] + line[3] == line[1] + line[2]):
            count += 1

print(count)