from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

# ID
username = driver.find_element(By.ID, "user-name")
username.send_keys("standard_user")

# CSS Selector
password = driver.find_element(By.CSS_SELECTOR, "#password")
password.send_keys("secret_sauce")

# XPath
login = driver.find_element(By.XPATH, "//input[@id='login-button']")
login.click()

print("Locator practice completed successfully!")

driver.quit()