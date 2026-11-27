count = 0

with open('9.txt', 'r', encoding='utf-8') as file:
    for line in file:
        nums = list(map(int, line.split()))

        rep = None
        non_rep = []

        for x in nums:
            if nums.count(x) > 1:
                rep = x
            else:
                non_rep.append(x)

        if rep is not None:
            if nums.count(rep) == 4 and len(non_rep) > 0:
                if rep >= sum(non_rep) / len(non_rep):
                    count += 1

print(count)
