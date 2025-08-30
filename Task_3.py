# Ініціалізуємо лічильники для сум 11 та 12
count_11 = 0
count_12 = 0

# Загальна кількість можливих комбінацій (6 * 6 * 6)
total_combinations = 0

# Три вкладені цикли для генерації комбінацій трьох кубиків
for i in range(1, 7):
    for j in range(1, 7):
        for k in range(1, 7):
            current_sum = i + j + k
            total_combinations += 1
            
            if current_sum == 11:
                count_11 += 1
            elif current_sum == 12:
                count_12 += 1

# Виводимо результати
print(f"Загальна кількість можливих комбінацій: {total_combinations}")
print(f"Кількість комбінацій для суми 11: {count_11}")
print(f"Кількість комбінацій для суми 12: {count_12}")

# Порівнюємо ймовірності
if count_11 > count_12:
    print("\nЙмовірніше отримати суму 11.")
elif count_12 > count_11:
    print("\nЙмовірніше отримати суму 12.")
else:
    print("\nЙмовірності отримати суму 11 та 12 рівні.")