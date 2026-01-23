import time
from selenium.webdriver.chrome.options import Options


from selenium import webdriver

from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
base_url = 'https://www.saucedemo.com/'
driver.get(base_url) #Открытие браузера
driver.maximize_window()
standard_user = 'standard_user'
password = "secret_saucer"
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
warning_error = driver.find_element(By.XPATH, "//h3[@data-test='error']")
value_warning_error = warning_error.text
assert value_warning_error == 'Epic sadface: Username and password do not match any user in this service'
print('good test - логин или пароль введен не верно')
time.sleep(5)
driver.refresh()
time.sleep(10)
driver.close()


