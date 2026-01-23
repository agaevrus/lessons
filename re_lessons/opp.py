# class car:
#     """Класс по созданию и работе с алфавитом"""
#     def __init__(self, marka, model, color):
#         self.marka = marka                  # атрибут экземпляра класса
#         self.model = model    # атрибут экземпляра класса
#         self.color = color    # атрибут экземпляра класса
#         print("Машина создана")
#
#
#
#     def description(self):
#         """Получение описания алфавита"""
#         description = (f"Название марки- {self.marka}, его модель - {self.model},"
#                        f" цвет - {self.color}")
#         print(description)
#
# transport = car("BMW", "X5", "black shadow")
# transport.description()    # Вызов метода

class Alphabet:
    """Класс по созданию и работе с алфавитом"""
    def __init__(self, title, abbreviation, list_letters):
        self.title = title                  # атрибут экземпляра класса
        self.abbreviation = abbreviation    # атрибут экземпляра класса
        self.list_letters = list_letters    # атрибут экземпляра класса
        print("Новый алфавит создан")

    def count_letter(self):
        count = (len(self.list_letters))
        print(f"Количество букв в алфавите равно: {count}")


russian = Alphabet("Русский", "RU", "абвгдеёжзийклмнопрстуфхцчшщъыьэюя")
russian.count_letter()

