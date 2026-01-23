class car:
    """Класс по созданию и работе с алфавитом"""
    def __init__(self, marka, model, color, speed):
        self.marka = marka                  # атрибут экземпляра класса
        self.model = model    # атрибут экземпляра класса
        self.color = color    # атрибут экземпляра класса
        self.speed = speed    # атрибут экземпляра класса
        #print("Машина создана")



    def description(self):
        """Получение описания алфавита"""
        description = (f"Название марки- {self.marka}, его модель - {self.model}, цвет - {self.color}, скорость = {self.speed}")
        print(description)

    def get_update(self):
        print(f"Скорость нашего авто равна {self.speed} километров в час")

    def speed_update(self, km):
        self.speed = km


class pikap(car):
    def __init__(self, marka, model, color, speed):
        super().__init__(marka, model, color, speed)

    def speed_update(self, km):
        self.speed = km



#pikap = pikap("Ford", "pickap", "white")
#transport = car("BMW", "X5", 'black shadow')
#transport.description()
# pikap.speed_update(300)
# transport.description()    # Вызов метода
#transport.speed = 280
# pikap.description()
# transport.speed_update(400)
# transport.get_update()