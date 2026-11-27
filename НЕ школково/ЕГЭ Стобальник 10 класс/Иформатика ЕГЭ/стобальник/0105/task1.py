f = open('1.txt')
lines = [[int(i) for i in line.split()] for line in f]
print(lines[0])