from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/javascript_alerts")

input("Page opened. Press Enter to open Prompt...")

driver.find_element(
    By.XPATH,
    "//button[contains(text(),'Click for JS Prompt')]"
).click()

input("Prompt is displayed. Press Enter to enter text...")

alert = driver.switch_to.alert

alert.send_keys("Hello Selenium")

input("Text entered. Press Enter to accept...")

alert.accept()

input("Prompt accepted. Press Enter to close...")

driver.quit()