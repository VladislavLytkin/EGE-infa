lst_A = []
for x in range(1, 200):
    for y in range(1, 200):
        for A in range(1, 200):
            if (x > 80) or (y > 70) or (3*x - 5*y < A):
                lst_A.append(A)
                print(min(lst_A))
print(min(lst_A))