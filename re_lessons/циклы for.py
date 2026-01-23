# students = ["Alex", "Ivan", "Semen", "Rustam", "Jasmin"]
# for f in students:
#     # if f == "Rustam":
#     #     var = "Specalist " + f
#     #     print(var)
#     print(len(f))


# Напишите код, который создаст список numbers
# numbers = [1, 2.5, 5, 7, 8, 3.9]
#
# # Сортируем
# num_sorted = sorted(numbers)
#
# #создания списка
# int_list = []
# float_list = []
#
# #цикл
# for i in num_sorted:
#     if isinstance(i, int):
#         int_list.append(i)
#     elif isinstance(i, float):
#         float_list.append(i)
# print(int_list)
# print(float_list)

# Давайте рассмотрим синтаксис:
#
# for переменная in объект:
#     блок кода, который будет выполняться для каждого элемента
# Где:
# переменная - переменная, которая будет последовательно принимать значения каждого элемента из объекта.
# объект - объект, по которому будет выполняться итерация (список, кортеж, строка, диапазон чисел и т.д.).
# блок кода - инструкции, которые будут выполняться для каждого элемента iterable.
# Одно из наиболее распространенных применений цикла for - это итерация по элементам списка:

# fruits = ['яблоко', 'банан', 'вишня']
# for fruit in fruits:
#     print(f"Я люблю {fruit}")
#
# #Счетчик итераций
# fruits = ['яблоко', 'банан', 'вишня']
#
# iteration_count = 0                             # Инициализация счетчика
#
# for fruit in fruits:
#     iteration_count += 1                        # Увеличиваем счетчик на 1
#
#
# print(f"Всего итераций: {iteration_count}")     # Вывод общего количества итераций


# fruits = ['яблоко', 'банан', 'вишня']
#
# iteration_count = 0
#
# for fruit in fruits:
#      if "б" in fruit:
#          print("В данном слове есть буква 'б'")
#          iteration_count += 1
#
# # Вывод общего количества итераций
# print(f"Количество элементов которые содержат букву 'б': {iteration_count}")

# #Функция enumerate() позволяет одновременно получать индекс и элемент, что делает подсчет итераций более удобным.
#
# fruits = ['яблоко', 'банан', 'вишня']
#
# for i, fruit in enumerate(fruits):(
#     print(f"Итерация {i}: {fruit}")
#
#
# fruits = ['яблоко', 'банан', 'вишня']
#
# for i, fruit in enumerate(fruits, start=1): # включение счетчика, по умолчанию 0. в параметр start Мы прописываем начальную точку отсчета, в данном случае это 1.
#
#     print(f"Итерация {i}: {fruit}")


# Для того ,чтобы посчитать сумму элементов списка, Мы можем воспользоваться следующей конструкцией:

# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
#
# sum_elements = 0             # Создание переменной для хранения суммы
#
#
# for element in numbers:
#     sum_elements += element # Добавляем текущий элемент к сумме
#
# print(f"Сумма всех элементов в списке: {sum_elements}")


# for num in range(1, 11):
#     num = num * num
#     print(num)
#
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#
# for num in numbers:
#         print(num ** 2)

# numbers = list(map(int, input().split()))
# sum_elements = sum(numbers)
# print(sum_elements)


# numbers = list(map(int, input().split()))
# sum_elements = 0
# for n in numbers:
#     if n % 2 == 0:
#         sum_elements += n
#
# print(sum_elements)

# films = input().split()
# for i, films in enumerate(films):
#     print(f"Индекс {i}: {films}")


# films = input().split()
# total = sum(len(i) for i in films)
# print(total)



# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
#
#   for num in numbers:
#       print(num * 7)
# #
# for num in range(1, 11):
#     num = num * 7
#     print(num)


# numbers = list(map(int, input().split()))
# for n, numbers in enumerate(numbers):
#     if n % 2 == 0:
#         print(numbers)

# numbers = list(map(int, input().split()))
# # sum_elements = 0
# # for n in numbers:
# #     sum_elements += n
# #     b = len(numbers)
# # print(sum_elements / b)

# a = input()
# for i in a:
#     index = (i[:-1])
#     print(index)

# a = input()
# for i in a:
#     if i.isalpha():
#       print(i)


# a = input()  #строка содержащая набор букв и цифр
# b = input() #буква по которой будет осуществляться поиск
# count = 0
# for i in a:
#     if i == b:
#         count += 1
# print(count)

# a = input()
# c = []
# for i in a:
#     if i == 'a':
#         c.append(i)
#     elif i == 'b':
#         c.append(i)
#     elif i == 'i':
#         c.append(i)
# print(len(c))


# b = []
# for i in range(1, 11):
#     b.append(i)
# #print(b)
# for i in range(5):
#     print(b[i])

numbers = list(map(int, input().split()))
number2 = list(map(int, input().split()))
a = sum(numbers)
b = sum(number2)
if a > b:
    print('1')
elif a < b:
    print('2')








# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
#
# sum_elements = sum(numbers)    # Получение суммы элементов списка
#
# print(f"Сумма всех элементов в списке: {sum_elements}")








