import time

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.maximize_window()
# driver.get("https://rahulshettyacademy.com/client/#/auth/login")
# driver.find_element(By.LINK_TEXT, "Forgot password?")
# time.sleep(2)
#
# driver.get("https://rahulshettyacademy.com/client/#/auth/password-new")
# driver.find_element(By.PARTIAL_LINK_TEXT, "Regist").click()
#
# driver.find_element(By.XPATH, "//input[@type='firstName']").send_keys("manisha")
# driver.find_element(By.XPATH, "//input[@id='lastName']").send_keys("sdseferf")
# driver.find_element(By.XPATH, "//input[@class='form-control ng-untouched ng-pristine ng-invalid' and @placeholder= 'email@example.com']").send_keys("csdfcerfer")
#
# choosedd= Select(driver.find_element(By.XPATH, "//select[@formcontrolname='occupation']"))
# choosedd.select_by_index(1)
#
# choosedd1= Select(driver.find_element(By.XPATH, "//select[@formcontrolname='occupation']"))
# choosedd1.select_by_value("3: Engineer")
#
# choosedd2= Select(driver.find_element(By.XPATH, "//select[@formcontrolname='occupation']"))
# choosedd2.select_by_visible_text("Scientist")



#dynamic dropdown

driver.get("https://rahulshettyacademy.com/dropdownsPractise/")
test1 = driver.find_element(By.ID, "autosuggest")
test1.send_keys("ind")
time.sleep(10)
country = driver.find_elements(By.CSS_SELECTOR, "li[class= 'ui-menu-item'] a")
time.sleep(4)
print(len(country))

for countryies in country:
    if countryies.text == "India":
        countryies.click()
        break

assert test1.get_attribute("value") == "India"