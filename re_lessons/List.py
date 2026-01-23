# personal = ["Alex", "Ivan", "Nastya", "Olga"]
# # print(personal)
# # #              0       1       2         3
# # result = personal[2] + " and " + personal[3]
# # print(result + " - The best couple")
# #
# # number = [1, 5, 6, 10]
# # #         0  1  2   3
# # num_1 = number[1] # ссылка на переменной
# # result = number[2] + number[3]
# # print(result + num_1)
# #
#
# # print(len(personal))
# # print([personal[-1]]) # к последнему сотруднику из списка
# # print(personal[0:4]) # от и до выводи из списка
# # print(personal[1:]) #Выведи с Ivan до конца
#
# # personal.append("Fedor")
# # print(personal)
#
# number = [1, 5, 6, 10]
# pn = []
# pn.append(personal)
# pn.append(number)
# print(pn)
#
# fruits = []    # пустой список
# fruits = ['яблоко', 'банан', 'вишня']    # список который содержит только строки
# numbers = [1, 2, 3, 4, 5]    # список который содержит только числа
# mixed_list = [1, 'Привет', 3.14, True]    # список который содержит разные типы данных

# Изменение элементов списка
# fruits = ["apple", "banana", "lemon"]
# fruits[0] = "Pink"
# print(fruits)

# Помимо оператора +, вы также можете использовать метод extend() для добавления элементов одного списка в конец другого списка:
# fruits = ['яблоко', 'банан']
# vegetables = ['морковь', 'картофель']
# fruits.extend(vegetables)
# print(fruits)

# Повтороние
# fruits = ['яблоко', 'банан']
# repeated_fruits = fruits * 3
# print(repeated_fruits)
#
# # element in list
# fruits = ['яблоко', 'банан', 'вишня']
# print('яблоко' in fruits)
# print('апельсин' in fruits)


# #.Метод insert() используется для вставки элемента в список по указанному индексу. Он сдвигает существующие элементы,
# начиная с указанного индекса, вправо, чтобы освободить место для нового элемента.
# Давайте рассмотрим синтаксис:
#
# list.insert(index, element)
# fruits = ['яблоко', 'банан', 'вишня']
# fruits.insert(3, 'paplsin')
# print(fruits)

# list.remove(element) Удаление
# fruits = ['яблоко', 'банан', 'вишня']
# fruits.remove('вишня')
# print(fruits)
#
# # sort сортировка
# num = [5, 2, 1, 4, 6, 3]
# num.sort()
# print(num)
#
#
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]
#
# sum_elements = sum(numbers)    # Получение суммы элементов списка
#
# print(f"Сумма всех элементов в списке: {sum_elements}")

#  Метод zip() - используется для объединения элементов из нескольких итерируемых объектов, таких как списки, кортежи или множества, в кортежи.
# numbers_list = [1, 2]
# str_list = ['one', 'two']
# result = zip(numbers_list, str_list)    # Передаем в метод названия списков, которые хотим объединить
# print(list(result))
#
#
# numbers_list = [1, 2, 3]
# str_list = ['one', 'two']
# result = zip(numbers_list, str_list)
# print(list(result))

# films = input().split()
# # result = films[1] + films[3]
# # print(result)
# # delete = films[2]
# films.remove(films[2])
# print(films)

# films = input().split()
# var_1 = films[2]
# films.insert(4, var_1)
# print(films)
#
# films.append(films[2])

# films = input().split()
# films.insert(3, "Титаник")
# print(films)
