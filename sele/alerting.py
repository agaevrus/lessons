import time

from selenium import webdriver
from selenium.webdriver.common.by import By

from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
options = webdriver.ChromeOptions()
options.add_experimental_option("detach", True)
g = Service()
driver = webdriver.Chrome(options=options, service=g)

driver.get('https://the-internet.herokuapp.com/javascript_alerts')
driver.maximize_window()
time.sleep(3) # пауза, для того, чтобы Мы визуально могли увидеть изменения

click_alert_button = driver.find_element(By.XPATH, "//button[@onclick='jsAlert()']")
click_alert_button.click()
print("click_alert_button")
time.sleep(3) # пауза, для того, чтобы Мы визуально могли увидеть изменения
driver.switch_to.alert.accept()
