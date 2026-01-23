# a = int(input('введите первое значение: '))
# b = int(input('введите второе значение: '))
#
# try:
#     result = int(a / b)
# except ZeroDivisionError:
#     result = 0
#     print("На 0 делить нельзя")
# print(f'Результат: ' + str(result))
#
# result_2 = a + b
# print(result_2)


# num_1=int(input("Введите первое число: "))
# num_2=int(input("Введите второе число: "))
#
# try:
#     result = num_1 / num_2
#     print(f"Результат деления: {result}")
# except ZeroDivisionError:
#     result = 0
#     print("На 0 делить нельзя")
# finally:
#     print("До скорых встреч")

# my_list = [10, 20, 30, 40, 50]
# num_index = input()
# try:
#     index  = int(num_index)
#     print(my_list[index])
# except IndexError:
#     print("Индекс вне диапазона")
# except ValueError:
#     print("Некорректный ввод: введите целое число")




my_list = [0, 2, 4]
var_1 = input()
var_2 = input()
try:
    index_1 = int(var_1)
    index_2 = int(var_2)
    result = my_list[index_1] // my_list[index_2]
    print("Good")
except IndexError:
    print("Индекс вне диапазона")
except ZeroDivisionError:
    result = 0
    print("Деление на ноль недопустимо")




