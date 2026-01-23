from faker import Faker

fake = Faker("ru_RU")
name = fake.first_name() # получение случайного имени с помощью библиотеки Faker

print(name) # вывод на печать случайного имени

adress = fake.address()  # получение случайного адреса с помощью библиотеки Faker
print(adress)

email = fake.email() # получение случайного email с помощью библиотеки Faker
print(email)
phone_number = fake.phone_number() # получение случайного номера телефона с помощью библиотеки Faker
print(phone_number)

full_name = fake.name()
print(full_name)
url = fake.url()
print(url)