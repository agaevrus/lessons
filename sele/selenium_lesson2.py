import time
from selenium.webdriver.chrome.options import Options
from selenium.webdriver import Keys


from selenium import webdriver

from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
base_url = 'https://www.saucedemo.com/'
driver.get(base_url) #Открытие браузера
driver.maximize_window()
standard_user = 'standard_user'
password = "secret_sauce"
# user_name = driver.find_element(By.ID,"user-name") #id
# user_name = driver.find_element(By.NAME,"user-name") # Name
user_name = driver.find_element(By.XPATH, "//*[@id='user-name']") #XPATH search consnole in devtools //input[@id='user-name']
user_password = driver.find_element(By.ID,"password")
time.sleep(1)
user_name.send_keys(standard_user)
time.sleep(1)
user_password.send_keys(password)
login_button = driver.find_element(By.ID,'login-button')
time.sleep(5)
login_button.click()
text_products = driver.find_element(By.XPATH, "//span[@class='title']")
print(text_products.text)
value_text_products = text_products.text
assert value_text_products == 'Products'
print('Заголовок корректен')
time.sleep(5)
menu_button = driver.find_element(By.XPATH, "//*[@id='react-burger-menu-btn']")
menu_button.click()
time.sleep(5)
about_menu = driver.find_element(By.XPATH, "//*[@id='about_sidebar_link']")
about_menu.click()
time.sleep(5)
url_page_about = "https://saucelabs.com/"
expected_url = driver.current_url
assert url_page_about == expected_url
time.sleep(5)
print("Correct page")
driver.back()
time.sleep(5)
expected_url = driver.current_url
assert url_page_about == base_url
print("ссылка корректна")
driver.close()

