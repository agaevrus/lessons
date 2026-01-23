# def new_function():
#     char = "аеёиоуыэюяАЕЁИОУЫЭЮЯ"
#     count = 0
#     text = input()
#     for i in text:
#         if i.lower() in char:
#             count += 1
#     print(f"{count}")
#
# new_function()
#
# def new_function():
#     # Получаем ввод от пользователя
#     input_string = input("Введите последовательность чисел через пробел: ")
#
#     # Преобразуем строку в список целых чисел
#     numbers = list(map(int, input_string.split()))
#
#     # Удаляем дублирующиеся элементы путём преобразования списка в set, затем снова превращаем в список
#     unique_numbers = sorted(set(numbers))
#
#
#     if len(unique_numbers) >= 2:
#         print(unique_numbers[-2])  # Выводим второй максимальный элемент
#     else:
#         print("Bad")  # Нет второго максимального
#
#
# # Тестируем функцию
# new_function()


# def new_function():
#     user_input = input()
#
#     total_sum = 0
#
#     for char in user_input:
#         if char.isdigit():
#             total_sum += int(char)
#
#     print(total_sum)
#
#
# new_function()
# def new_function():
#     # Запрашиваем у пользователя ввод
#     user_input = input("Введите элементы через пробел: ")
#
#     # Разбиваем строку на список элементов по пробелам
#     elements = user_input.split()
#
#     # Получаем уникальные элементы, сохраняя порядок их появления
#     unique_elements = []
#     for element in elements:
#         if element not in unique_elements:
#             unique_elements.append(element)
#
#     # Выводим каждый уникальный элемент на отдельной строке
#     for element in unique_elements:
#         print(element)
#
#
# # Пример вызова функции
# new_function()

# import math
# def new_function():
#     radius = float(input())
#     area = math.pi * (radius ** 2)
#     print(int(area))
#
# new_function()
# def new_function():
#     full_name = input("Введите ФИО (Фамилия Имя Отчество): ").strip()
#     parts = full_name.split()
#     if len(parts) != 3:
#         print()
#         return
#
# new_function()

# def new_function():
#     a = int(input())
#     b = int(input())
#
#     if a > b:
#         result = a - b
#         return result
#     elif a < b:
#         return "Не хватает денежных средств"
#     else:
#         return "0"
#
#
# print(new_function())
t  = 500
f = 3000
def new_function():
    a = int(input()) #первое число - количество гостей которые будут есть
    b = int(input()) #второе число - количество гостей которые будут пить чай

    if a >= b:
        result = (a * f) + (b * t)
        return result
    else:
        return "Bad"


print(new_function())





