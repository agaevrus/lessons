# name = "Ivan"
# a = "Hello {}"
# result = a.format(name) # добвяляет в фигурные строки значение
# print(result)

# first_name = "Ivan"
# last_name = "Ivanov"
# a = '{} {}'
# result = a.format(first_name,last_name)
# print("My name is : " + result)
#
# result = f'{first_name} {last_name}'
# print("My name is : " + result)

# a = input()
# b = input()
# c = '{} {}'
# b = c.format(a, b)
# print(b)

# a = input()
# b = input()
# result = f'{a} {b}'
# print(result)
#Напишите код, который принимает два значения (каждое с новой строки) - строка и символ который нужно удалить, дальше произвести удаление лишних символов, c пробелами

# a = str(input()).strip('*# ')
# b = str(input()).strip('*# ')
# c = a + b
# print(c)


a = str.upper(input())
b = str.lower(input())
c = a + ' ' + b
print(c)
