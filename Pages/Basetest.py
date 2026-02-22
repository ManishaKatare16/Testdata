import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/angularpractice/")
driver.find_element(By.NAME, "name").send_keys("manisha")
driver.find_element(By.NAME, "email").send_keys("manisha@gmail.com")
driver.find_element(By.XPATH, "//input[@placeholder= 'Password']").send_keys("123456")
check1= driver.find_element(By.ID, "exampleCheck1")
check1.click()
dropdown= Select(driver.find_element(By.ID, "exampleFormControlSelect1"))
dropdown.select_by_visible_text("Female")
driver.find_element(By.NAME, "bday").send_keys("16/01/1998")
driver.find_element(By.XPATH, "//input[@type='submit']").click()
driver.find_element(By.XPATH, "//input[@type='submit']").click()
message = driver.find_element(By.CLASS_NAME, "alert-success").text
print(message)

assert "Success!" in message