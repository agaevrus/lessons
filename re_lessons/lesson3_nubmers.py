# num_1 = 5
# num_2 = 10
# result = (num_1 * num_2)
# num_3 = 2**5
# print(num_3) #/ ** в стпень
#
# num_1 = 13
# num_2 = 4
# result = num_1 % num_2
# print(result)
#
# num_1 = 50
# num_2 = 8
# result = num_1 //  num_2
# print(result)
#
# num_1 = 50
# num_2 = 8
# result = num_1 %  num_2
# print(result)
# 8*6=48
# 50-48=2

# num_1 = 10
# num_2 = 10
# print(num_1<=num_2)

#round(x, n) - округляет число x до n знаков после запятой.
# num_1 = 10
# num_2 = 3
# result = num_1 / num_2
# print(result)
#
# num_1 = 10
# num_2 = 3
# print(round(10/3, 4))
# print(abs(num_1))

##3)max(x, y) - нахождения максимального значения из двух или более аргументов и min минимальное
# print(max(5, 10))
# print(min(5, 10))

#5)sum() - используется для вычисления суммы элементов в итерируемом объекте, таком как список, кортеж или множество.

# Синтаксис:
#
# sum(iterable, start=0)
#Сумма с начальным значением

numbers = [10, 20, 30]
total = sum(numbers, 100)
print(total)
# Где:
# iterable - итерируемый объект, элементы которого нужно суммировать.
# start - необязательный параметр, который задает начальное значение суммы. Если не указан, по умолчанию равен 0.
#
# Функция sum() возвращает сумму всех элементов в iterable.
# Рассмотрим примеры использования:
#
# Сумма элементов списка

numbers = [1, 2, 3, 4, 5]
total = sum(numbers)
print(total)

# Результат: 15
# Сумма элементов кортежа

points = (1.5, 2.3, 4.1)
total = sum(points)
print(total)
#Результат: 7.9

#Сумма элементов множества

unique_numbers = {10, 20, 30, 40, 50}
total = sum(unique_numbers)
print(total)

x = 10 / 3
print(type(x))