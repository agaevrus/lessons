var_1 = 5
var_2 = 10
result = var_1 + var_2
print("Результат :" + str(result))

age = 35
info = 'мой возраст' + ':' + str(age)
print(info)

#Отдельные символы в строке можно получить, используя индексацию. Индексация в Python начинается с 0,
# то есть первый символ будет начинаться с 0, а не с 1, как Мы привыкли в жизни.
name = 'Иван'
print(name[0])
print(name[3])

#Повторение строки - Мы можем умножить строку на число и получить повторение значения строки
name = 'Иван'
print(name * 3)
#strip() - возвращает новую строку с удаленными пробельными символами с начала и конца строки.
message = '   Hello, world!   '
print(message.strip())
#Метод strip() также может принимать аргумент, указывающий, какие символы нужно удалить
message = '---Hello, world!---'
print(message.strip('-'))

#Верхний регистр upper()
message = 'hello, world!'
upper_message = message.upper()
print(upper_message)

#title() - используется для преобразования строки в "титульный регистр", где первая буква каждого слова становится заглавной, а остальные буквы - строчными.
message = 'hello, world!'
titled_message = message.title()
print(titled_message)

#isdigit() isdigit() учитывает только стандартные десятичные цифры (0-9) и не распознает римские цифры или другие числовые символы, такие как дроби или числители валют.
num_1 = '12345'
print(num_1.isdigit())


#Для того, чтобы посмотреть все методы для типа данных строка, нам необходимо прописать следующее:

str = 'Hello'    # переменная содержащая значение в виде строки
print(dir(str))

#метод startswith() - используется для проверки, начинается ли строка с указанного префикса.
my_str = 'Discworld'
result = my_str.startswith('Disc')
print(result)

#метод endswith() - используется для проверки, заканчивается ли строка на указанный суффикс
my_str = 'Discworld'
result = my_str.endswith('rld')
print(result)

#метод find() - используется для поиска подстроки в строке.
var = 'Hello, World.'
var_index = var.find('World', 7, 12) #нидекс var.find('World', 1 12)
print(var_index)

#Срезы (или "слайсы")
# string[start:end:step]
# start — индекс, с которого начинается срез (включительно).
# end — индекс, на котором срез заканчивается (исключительно).
# step — шаг, с которым выбираются элементы.
#
# Если параметры не указаны, используются значения по умолчанию:
# start — 0 (начало строки)
# end — длина строки
# step — 1 (каждый элемент)
text = "Привет, мир!"
substring = text[0:6]
print(substring)

text = "Привет, мир!"
last_word = text[-4:]
print(last_word)

#Получение среза с определенным шагом

text = "Привет, мир!"
every_second_char = text[::2]
print(every_second_char)

text = "Привет, мир!"
modified_text = text[:9] + "все!"
print(modified_text)

#Реверс строки
text = "Привет, мир!"
reversed_text = text[::-1]
print(reversed_text)

s = "Python"
first_1 = s[0]
print(first_1)