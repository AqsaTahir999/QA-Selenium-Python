from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/javascript_alerts")

input("Page opened. Press Enter to click the alert button...")

# Click the JavaScript Alert button
driver.find_element(By.XPATH, "//button[contains(text(),'Click for JS Alert')]").click()

input("Alert is displayed. Press Enter to accept it...")

# Accept the alert
alert = driver.switch_to.alert
alert.accept()

input("Alert accepted. Press Enter to close...")

driver.quit()