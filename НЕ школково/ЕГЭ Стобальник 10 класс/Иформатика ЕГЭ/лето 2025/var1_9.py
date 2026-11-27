file = open('Flash24_var1_9.xlsx')
count = 0
for x in file:
    x = list(map(int, x.split()))
    povt = [i for i in x if x.count(i) == 3]
    nepovt = [i for i in x if x.count(i) == 1]
    if len(povt) == 3:
        if len(nepovt) == 1:
            if(povt[0] * 3) ** 2 < nepovt[0] ** 2 + nepovt[1] ** 2 + nepovt[2] ** 2:
                count += 1
print(count)