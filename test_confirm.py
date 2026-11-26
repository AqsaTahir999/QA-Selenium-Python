from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/javascript_alerts")

input("Page opened. Press Enter to open Confirm popup...")

driver.find_element(
    By.XPATH,
    "//button[contains(text(),'Click for JS Confirm')]"
).click()

input("Confirm popup is displayed. Press Enter to click Cancel...")

alert = driver.switch_to.alert

alert.dismiss()

input("Cancel clicked. Press Enter to close...")

driver.quit()