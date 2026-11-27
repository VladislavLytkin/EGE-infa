import sys

try:
    with open('17 (4).txt', 'r') as file:
        lst = [int(x) for x in file]
except FileNotFoundError:
    print("Файл не найден. Проверь путь.")
    sys.exit()

if len(lst) < 3:
    print("В файле меньше 3 чисел")
    sys.exit()

pivots = [x for x in lst if x > 0 and str(x).endswith('25')]

if not pivots:
    print("Не найдено чисел-кандидатов для pivot (оканчивающихся на 25)")
    sys.exit()

max_pivot = max(pivots)

count = 0
max_sum = 0

for i in range(len(lst) - 2):
    triplet = lst[i:i+3]
    current_sum = sum(triplet)
    
    if current_sum <= max_pivot:
        four_digit_count = sum(1 for x in triplet if 1000 <= x <= 9999)
        
        if four_digit_count == 2:
            count += 1
            if current_sum > max_sum:
                max_sum = current_sum

print(f"Количество троек: {count}")
print(f"Максимальная сумма: {max_sum}")

lst = [1, 6, 11, 30, 17, 10, 4, 1, 11, 5, 14, 1, 8, 20, 25, 15, 16, 4, 21, 3, 31, 12, 17, 13, 6]
sorted_lst = sorted(lst)
print(sorted_lst[:23])