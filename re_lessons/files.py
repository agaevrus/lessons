# var = input("Напиши что-нибудь")
# fw = open('doc/file.txt', 'a')
# fw.write("Hello World\n")
# fw.write(var)
# fw.close()

# a - запись и добавление
# w - запись и удаление предыдущего
# fw = open('doc/file2.txt', 'w')
# fw.write("Hello World1\n")
# fw.close()

# r -- чтение файла
# fr = open('doc/file.txt', 'r')
# text = fr.read()
# fr.close()
# print(text)

#Чтение файла построчно Метод readline() - используется для чтения одной строки из файла.
# Этот метод возвращает строку, включая символ новой строки ('\n'), если он присутствует в конце строки.
# file = open('doc/file.txt', 'r')    # Открываем файл
# first_line = file.readline()       # Читаем первую строку
# print(first_line)                  # Выводит первую строку файла
# file.close()                       # Закрываем файл

# Метод readlines() - читает все строки из файла и возвращает их в виде списка.
# Рассмотрим на примере:
# file = open('doc/file.txt', 'r')    # Открываем файл для чтения
# lines = file.readlines()           # Читаем все строки в список
# file.close()                       # Закрываем файл
# print(lines)                       # Выводим полученный список строк

# Так же можно вывести на печать построчно данные строки

# file = open('doc/file.txt', 'r')  # Открываем файл для чтения
# lines = file.readlines()         # Читаем все строки в список
# file.close()                     # Закрываем файл
#
# for i in range(len(lines)):      # Используем классическую форму цикла for для вывода строк
#     print(lines[i].strip())      # Используем strip() для удаления символов новой строки


# value_1 = input()
# value_2 = input()
# fw = open('doc/file.txt', 'w')
# fw.write(value_1 + value_2)
# fw.close()
# print(f"{value_1}\n{value_2}\n")

# Получаем входные данные от пользователя и преобразуем их в список

# Получаем входные данные от пользователя и преобразуем их в список
# films = input().split()

# Открываем файл file.txt для записи
# with open('file.txt', 'w') as f:
#     # Перебираем названия фильмов и записываем каждое в отдельную строку
#     for film in films:
#         f.write(film + "\\\n")
#
#
# # Теперь читаем созданный файл обратно
# with open('file.txt', 'r') as f:
#     # Читаем весь файл целиком и получаем список строк
#     content = f.readlines()
#
#     # Количество строк равно количеству элементов в списке
#     num_lines = len(content)
#
# # Выводим количество строк на экран
# print(num_lines)

# value_1 = input()
#
# with open('file_1.txt', 'w') as f1:
#     f1.write(value_1)
#
# with open('file_1.txt', 'r') as f1, open('file_2.txt', 'w') as f2:
#     content = f1.read()
#     f2.write(content)
#
# with open('file_2.txt', 'r') as f2:
#     print(f'{f2.read()}')

# Читаем список фильмов, разделённых пробелом
films = input().split()

# Записываем каждый фильм в отдельный ряд файла
with open('file.txt', 'w') as f:
    for film in films:
        f.write(f"{film}\\n")

# Чтение файла и вывод каждого фильма с пятью звёздочками между элементами
with open('file.txt', 'r') as f:
    data = f.read().strip().split('\\n')
    for i, movie in enumerate(data):
        print(movie)
        if i != len(data)-1:
            print("*****")



