class car:
    def __init__(self, model, year, enigne, price, mileage):
        self.model = model                  # атрибут экземпляра класса
        self.year = year    # атрибут экземпляра класса
        self.enigne = enigne    # атрибут экземпляра класса
        self.price = price
        self.mileage = mileage
        self.counttypes = 4
        #print("Машина создана")



    def description(self):
        description = (f"Модель - {self.model}, года выпуска - {self.year}, Объем двигаетля - {self.enigne} л.с, "
                       f"Стоимость от {self.price} рублей, пробег = {self.mileage} километров"
                       f", кол - во шин = {self.counttypes}")
        print(description)




class truck(car):
    def __init__(self, model, year, enigne, price, mileage):
        super().__init__(model, year, enigne, price, mileage)

    def type_update(self, cnt):
        self.counttypes = cnt




transport = car("Москвич", 2024, 150, 1200000, 10)
transport.description()
truck = truck("КАМАЗ", 1995, 300, 3000000, 20000)
truck.type_update(8)
truck.description()
