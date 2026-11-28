# Вариант 24. Задание 1.
# Вывести числа от A до B включительно (A < B).
# Число A вывести один раз, A + 1 — два раза и так далее.

try:
    a = int(input(" Введите A: "))
    b = int(input(" Введите B: "))
    if a < b:
        count = 1
        for i in range(a, b + 1):
            for j in range(count):
                print(i, end=" ")
            count += 1
        print()
    else:
        print(" A должно быть меньше B.")
except ValueError:
    print(" Введите целые числа.")
