from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
checkbox = driver.find_elements(By.ID, "checkbox-example")

print(len(checkbox))