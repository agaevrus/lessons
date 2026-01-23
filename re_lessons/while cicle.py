# a = 10
# b = [1, 2, 3, 4, 5]
# while a >= 1:
#     a = a - 1
#     print(a)

# while условие: блок кода, который будет выполняться, пока условие истинно

# my_list = [1, 2, 3, 4, 5, 6, 7, 8]    # Создаем список
# index = 0
#
# while index < len(my_list):
#     print(my_list[index])    # Печатаем текущий элемент
#     index += 1               # Увеличиваем индекс на 1


# numbers = [2, 7, 12, 4, 9, 15, 3]  # Пример списка для теста
# numbers = list(map(int, input().split()))
# i = 0
#
# while i < len(numbers):
#     if numbers[i] > 7:
#         print(numbers[i])
#     i += 1


# numbers = list(map(int, input().split()))
#
# i = 0
#
# while i < len(numbers):
#     # Проверяем число на нечётность
#     if numbers[i] % 2 != 0:
#         print(numbers[i] ** 2)
#
#     # Переход к следующему элементу списка
#     i += 1


# films = input().split()
# i = 0
# while i < len(films) and films[i].isalpha():
#         print(films[i])
#         i += 1



# a = int(input())  # ввод числа от пользователя
#
# i = 1  # начальное значение делителя
# while i <= a:
#     if a % i == 0:  # проверяем, делится ли число нацело
#         print(i)
#     i += 1

# ввод исходных данных
# initial_fuel = int(input())
# min_fuel = int(input())
#
# days = 0           # счётчик дней
# current_fuel = initial_fuel  # текущее количество бензина в баке
#
# while current_fuel > min_fuel:
#     days += 1                # добавляем один день
#     fuel_consumption = initial_fuel * 0.1  # расходуем ежедневно 10% от первоначальной заправки
#     current_fuel -= fuel_consumption     # уменьшаем текущий запас топлива
#
# print(days)

# Чтение двух целых чисел
# a = int(input("Введите число a: "))
# b = int(input("Введите число b: "))
#
# # Объявляем переменную для хранения суммы
# total_sum = 0
#
# # Цикл for не используем, делаем цикл while
# i = a
#
# while i <= b:
#     total_sum += i   # добавляем текущее значение к сумме
#     i += 1           # увеличиваем счётчик
#
# print(total_sum)

#
# n = int(input())
# count = 1
# while count <= n:
#     print(count)
#     count += 1

# numbers = list(map(int, input().split()))
#
# index = 0
# while index < len(numbers):
#     number = numbers[index]
#     divisor_count = 0  # количество делителей
#     check_divisor = 1  # начнём проверять делимость с единицы
#
#     while check_divisor <= number:
#         if number % check_divisor == 0:
#             divisor_count += 1
#         check_divisor += 1
#
#     if divisor_count == 2:  # если ровно два делителя, значит число простое
#         print(number)
#
#     index += 1




numbers = list(map(int, input().split()))

index = 0
while index < len(numbers) and numbers[index] > 7:
    print(numbers[index])
    index += 1












