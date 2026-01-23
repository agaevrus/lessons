import time
import datetime

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common import keys
from selenium.webdriver.common.by import By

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
login_button = driver.find_element(By.ID,'login-button')
time.sleep(5)
login_button.send_keys(Keys.RETURN)
print("введен энтер")
time.sleep(15)
filtering = driver.find_element(By.XPATH, "//select[@data-test='product-sort-container']")
filtering.click()
print("фильтра нажат")
time.sleep(10)
filtering.send_keys(Keys.DOWN)
time.sleep(5)
filtering.send_keys(Keys.RETURN)
time.sleep(10)
add_cart = driver.find_element(By.XPATH, "//*[@id='add-to-cart-sauce-labs-backpack']")
add_cart.click()
time.sleep(5)
go_cart = driver.find_element(By.XPATH, "//*[@id='shopping_cart_container']")
go_cart.click()
time.sleep(5)
remove_item = driver.find_element(By.XPATH, "//*[@id='remove-sauce-labs-backpack']")
remove_item.click()
time.sleep(5)
return_store = driver.find_element(By.XPATH, "//*[@id='continue-shopping']")
return_store.click()
time.sleep(10)
driver.close()

