# person = {
#     "name": "Rustam",
#     "age": 35,
#     "city": "MSC"
# }
# print(person)
#
# name_person = person["name"]    # Создание отдельной переменной
# print(name_person)
#
# print(person["name"])    # Вывод на печать через обращение к ключу
#
# print(person.get("age"))    # Вывод на печать через обращение к ключу, через метод get()
#
# person["email"] = "rustam@mail.ru"    # Добавление нового ключа в словарь и его значение
#
# print(person)    # Распечатаем новое содержимое словаря
#
# del person["email"]    # Удаление ключа email
# print(person)    # Распечатаем, чтобы посмотреть содержимое после  изменений
#
# # Давайте рассмотрим синтаксис:
# #
# # dictionary.values()
# # Где:
# # dictionary - словарь, из которого нужно получить список ключей
# #
# # Рассмотрим пример:
#
# person = {
#     "name": "Alex",
#     "age": 30,
#     "city": "SPB",
# }
#
# values = person.values()
# print(values)
#
# # Результат: dict_values(['Alex', 30, 'SPB'])
# colors = {"red", "green", "blue"} #создания множества
#
# colors = set(["red", "green", "blue"]) #создания множества
new_dict = {'file1.txt': 10, 'file2.txt': 100, 'file3.txt': 101, 'file4.txt': 200, 'file5.txt': 5, 'file6.txt': 305}
for k, v in new_dict.items():
    if v > 100:
        print(k)




