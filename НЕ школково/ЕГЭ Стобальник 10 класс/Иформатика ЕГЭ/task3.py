with open ('10.txt', 'r') as file:
    count = 0
    for line in file:
        if 'ромашов' in line:
            count += 1
print(count)