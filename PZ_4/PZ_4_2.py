# Вариант 24. Задание 2.
# Найти частное и остаток от деления положительных N на K,
# используя только сложение и вычитание.

try:
    n = int(input(" Введите N: "))
    k = int(input(" Введите K: "))
    if n > 0 and k > 0:
        count = 0
        while n >= k:
            n -= k
            count += 1
        print(" Частное:", count)
        print(" Остаток:", n)
    else:
        print (" Числа должны быть положительными ")
except ValueError:
    print ("те целые числа")
