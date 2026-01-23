import time

from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


options = webdriver.ChromeOptions()
options.add_argument("--headless")
driver = webdriver.Chrome(options=options, service=ChromeService(ChromeDriverManager().install()))

base_url = 'https://www.saucedemo.com/'

driver.get(base_url)

driver.maximize_window()
print("Good")
standard_user = 'standard_user'
password = "secret_sauce"
# user_name = driver.find_element(By.ID,"user-name") #id
# user_name = driver.find_element(By.NAME,"user-name") # Name
user_name = driver.find_element(By.XPATH, "//*[@id='user-name']") #XPATH search consnole in devtools //input[@id='user-name']
user_password = driver.find_element(By.ID,"password")
time.sleep(1)
user_name.send_keys(standard_user)
time.sleep(5)
user_password.send_keys(password)
user_name.send_keys(Keys.CONTROL + "a")    # выделяем содержимое поля
user_name.send_keys(Keys.DELETE)
print("deleted name")
user_password.send_keys(Keys.CONTROL + "a")    # выделяем содержимое поля
user_password.send_keys(Keys.DELETE)
print("deleted password")
time.sleep(5)
driver.close()