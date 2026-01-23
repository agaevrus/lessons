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
time.sleep(3)
login_button.send_keys(Keys.RETURN)
print("введен энтер")
time.sleep(3)
#driver.execute_script("window.scrollTo(0, 300);") #скорллинг (x, y)
actions = ActionChains(driver)    #создание экземпляра класса для перемещения по окну браузера
element = driver.find_element(By.XPATH, '//*[@id="item_3_img_link"]/img')    #поиск элемента на странице, с указанием локатора (для примера взят товар в самом низу страницы)
actions.move_to_element(element).perform()
time.sleep(5)
print("скрорлинг завершен")
driver.save_screenshot(location + name_screenshot)
time.sleep(10)
driver.close()

