import time
import datetime

from selenium import webdriver
from selenium.webdriver import Keys, ActionChains
from selenium.webdriver.common import keys
from selenium.webdriver.common.by import By


now_date = datetime.datetime.now().strftime("%H.%M.%S-%Y.%m.%d")
print(now_date)
name_screenshot = "screenshot " + now_date + ".png"
location = "C:\\Users\\rusta\\Desktop\\projectPython\\lessons\\sele\\screen\\"
print('now')
driver = webdriver.Chrome()
driver.get('https://www.saucedemo.com/') #Открытие браузера
driver.maximize_window()
# user_name = driver.find_element(By.ID,"user-name") #id
# user_name = driver.find_element(By.NAME,"user-name") # Name
user_name = driver.find_element(By.XPATH, "//*[@id='user-name']") #XPATH search consnole in devtools //input[@id='user-name']
user_password = driver.find_element(By.ID,"password")
time.sleep(2)
user_name.send_keys('standard_user')
time.sleep(2)
user_password.send_keys('secret_sauce')
user_name.send_keys(Keys.CONTROL + "a")    # выделяем содержимое поля
user_name.send_keys(Keys.DELETE)
user_password.send_keys(Keys.CONTROL + "a")    # выделяем содержимое поля
user_password.send_keys(Keys.DELETE)
time.sleep(5)
driver.close()


