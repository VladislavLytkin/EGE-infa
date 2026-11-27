count = 0
str_count = 0
dick = {}
with open('9 (2).txt', 'r', encoding='utf-8') as file: 
    for line in file:
        flag=False
        line = list(map(int, line.replace(',', ' ').split()))
        
        repeated_3 = [x for x in set(line) if line.count(x) == 3]
        
        non_repeat = [x for x in set(line) if line.count(x) == 1]

        if len(repeated_3) > 0 and len(non_repeat) > 0:
            mean_rep = sum(repeated_3) / len(repeated_3)
            mean_non = sum(non_repeat) / len(non_repeat)
            
            if mean_rep < mean_non:
                count += 1
                flag=True

        str_count += 1

        if flag:
            dick[str_count] = line

print(count, str_count)
print(dick)


print(bin(6763))