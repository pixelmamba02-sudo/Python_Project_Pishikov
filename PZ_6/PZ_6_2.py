# Вариант 24. Задание 2.
# Переписать в список B сначала элементы списка A с чётными
# номерами, затем с нечётными. Условный оператор не использовать.

import random

n = int(input(" Введите размер списка: "))
a = []
b = []
for i in range(n):
    a.append(random.randint(0, 100))
print(" Исходный список:", a)

for i in range(1, n, 2):
    b.append(a[i])
for i in range(0, n, 2):
    b.append(a[i])
print("Результирующий список:", b)
