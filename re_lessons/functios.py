# num_1 = 10
# num_2 = 20
# result = num_1 + num_2
# print(result)
#
# num_1 = 50
# num_2 = 20
# result = num_1 + num_2
# print(result)

# def summ(num_1, num_2):
#     result = num_1 + num_2
#     print(result)
#
# summ("hellow", " world")
# name = input()
# age = input()
# def hi(name, age):
#     result = name + " " + age
#     return result
#     #print(result) можем заменить на return result
#     #print("Hello " + name + " mne " + age + " year")
# #hi(name,  age)
# h = hi(name,  age)
# print(h)
#

def greet(name, message="Привет"):
    print(f"{message}, {name}!")


greet("Иван")
greet("Мария", "Здравствуйте")

# Результат: Привет, Иван!
#
# Результат: Здравствуйте, Мария!