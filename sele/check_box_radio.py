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
driver.get('https://demoqa.com/checkbox') #Открытие браузера
driver.maximize_window()
time.sleep(2)
driver.refresh()
time.sleep(5)
print('page is refreshed')
check_box = driver.find_element(By.XPATH, "//*[@id='tree-node']/ol/li/span/label/span[1]") #XPATH search consnole in devtools //input[@id='user-name']
check_box.click()
print('чек-бокс выбран')
time.sleep(2)
arrow_down = driver.find_element(By.XPATH, "//*[@id='tree-node']/ol/li/span/button")
arrow_down.click()
time.sleep(10)
check_box.click()
driver.close()
