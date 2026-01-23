import time

from selenium import webdriver
from selenium.webdriver.common.by import By

from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

# Создаём объект опций
chrome_options = Options()
# Добавляем флаг для режима гостя
chrome_options.add_argument("--guest")
#chrome_options.add_argument("--headless")
# Можно также отключить некоторые предупреждения (опционально)
chrome_options.add_argument("--no-first-run")
chrome_options.add_argument("--no-default-browser-check")
# Инициализируем драйвер с опциями
driver = webdriver.Chrome(
    service=Service(),  # путь к chromedriver, если нужно
    options=chrome_options)
driver.get('https://www.saucedemo.com/') #Открытие браузера
driver.maximize_window()
user_name = driver.find_element(By.XPATH, "//*[@id='user-name']") #XPATH search consnole in devtools //input[@id='user-name']
user_password = driver.find_element(By.ID,"password")
time.sleep(1)
user_name.send_keys('standard_user')
print('Логин введен')
time.sleep(1)
user_password.send_keys('secret_sauce')
print('Пароль введен')
login_button = driver.find_element(By.ID,'login-button')
print('Вход осуществлен')
time.sleep(1)
login_button.click()
time.sleep(3)
###item1#######item1####
item_1 = driver.find_element(By.XPATH, "//*[@id='item_4_title_link']/div")
item_1_name = item_1.text
print(item_1_name)
add_cart_1 = driver.find_element(By.XPATH, "//*[@id='add-to-cart-sauce-labs-backpack']")
add_cart_1.click()
print('Товар добавлен')
time.sleep(1)
price_1 = driver.find_element(By.XPATH, "//*[@id='inventory_container']/div/div[1]/div[2]/div[2]/div")
item_price_1 = price_1.text
print(item_price_1)
time.sleep(2)
###item2#######item2####
item_2 = driver.find_element(By.XPATH, "//*[@id='item_0_title_link']/div")
item_2_name = item_2.text
print(item_2_name)
add_cart_2 = driver.find_element(By.XPATH, "//*[@id='add-to-cart-sauce-labs-bike-light']")
add_cart_2.click()
print('товар добавлен')
time.sleep(1)
price_2 = driver.find_element(By.XPATH, "//*[@id='inventory_container']/div/div[2]/div[2]/div[2]/div")
item_price_2 = price_2.text
print(item_price_2)
time.sleep(2)
go_cart = driver.find_element(By.XPATH, "//*[@id='shopping_cart_container']")
go_cart.click()
print('Переход в корзину')
time.sleep(5)
#######################compare1############
in_cart_1 = driver.find_element(By.XPATH, "//*[@id='item_4_title_link']/div")
cart_1_name = in_cart_1.text
assert cart_1_name == item_1_name
print("имя #1 товара " + cart_1_name + ' = ' + item_1_name)
time.sleep(1)
in_cart_price = driver.find_element(By.XPATH, "//*[@id='cart_contents_container']/div/div[1]/div[3]/div[2]/div[2]/div")
in_cart_price_1 = in_cart_price.text
assert in_cart_price_1 == item_price_1
print("Цена совпадает " + in_cart_price_1 + ' = ' + item_price_1)
#######################compare2############
in_cart_2 = driver.find_element(By.XPATH, "//*[@id=\'item_0_title_link']/div")
cart_2_name = in_cart_2.text
assert cart_2_name == item_2_name
print("имя товара #2 " + cart_2_name + ' = ' + item_2_name)
time.sleep(1)
in_carts_price_2 = driver.find_element(By.XPATH, "//*[@id='cart_contents_container']/div/div[1]/div[4]/div[2]/div[2]/div")
price_2 = in_carts_price_2.text
assert price_2 == item_price_2
print("Цена совпадает " + price_2 + ' = ' + item_price_2)
time.sleep(2)
checkout = driver.find_element(By.XPATH, "//*[@id='checkout']")
checkout.click()
print("Checkout: Your Information")
#########Checkout: Your Information
name = driver.find_element(By.ID, "first-name") #XPATH search consnole in devtools //input[@id='user-name']
surname = driver.find_element(By.ID,"last-name")
zip_code = driver.find_element(By.ID,"postal-code")
time.sleep(1)
name.send_keys('Рустам')
print('Имя введено')
time.sleep(1)
surname.send_keys('Агаев')
print('Фамилия введено')
time.sleep(1)
zip_code.send_keys('119421')
print('Zip-код введен')
time.sleep(2)
continue_to = driver.find_element(By.ID, "continue")
continue_to.click()
print('Данные введены')
time.sleep(6)
#######################compare1############
in_cart_f_1 = driver.find_element(By.XPATH, "//*[@id='item_4_title_link']/div")
cart_1_final = in_cart_f_1.text
assert cart_1_final == cart_1_name
print("имя #1 товара " + cart_1_final + ' = ' + cart_1_name)
time.sleep(1)
in_cart_price_f = driver.find_element(By.XPATH, "//*[@id='checkout_summary_container']/div/div[1]/div[3]/div[2]/div[2]/div")
in_cart_price_1_final = in_cart_price_f.text
assert in_cart_price_1_final == item_price_1
print("Цена совпадает " + in_cart_price_1_final + ' = ' + in_cart_price_1)
#######################compare2############
in_cart_2_f = driver.find_element(By.XPATH, "//*[@id='item_0_title_link']/div")
cart_2_name_final = in_cart_2_f.text
assert cart_2_name == item_2_name
print("имя #2товара  " + cart_2_name_final + ' = ' + cart_2_name)
time.sleep(1)
in_carts_price_2_f = driver.find_element(By.XPATH, "//*[@id='checkout_summary_container']/div/div[1]/div[4]/div[2]/div[2]/div")
price_2_final = in_carts_price_2_f.text
assert price_2_final == item_price_2
print("Цена совпадает " + price_2_final + ' = ' + price_2)
time.sleep(5)
num = float(price_2_final.replace("$", ""))
num_2 = float(in_cart_price_1_final.replace("$", ""))
result_1 = num - 1.0
result_2 = num_2 - 1.0
summa = result_1 + result_2
print(f'Сумма с вычетом 1 доллара: {summa}')
########Price Total#######
price_total = driver.find_element(By.XPATH, "//*[@id='checkout_summary_container']/div/div[2]/div[6]")
price_total_summary = price_total.text
summary = float(price_total_summary.replace("Item total: $", ""))
print(price_total_summary)
assert num + num_2 == summary
print('good')
time.sleep(2)
driver.back()
print("переход назад")
time.sleep(2)
driver.forward()
time.sleep(2)
print("переход вперед")
driver.close()

