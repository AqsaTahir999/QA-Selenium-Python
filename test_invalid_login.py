from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

driver.find_element(By.ID, "user-name").send_keys("wrong_user")
driver.find_element(By.ID, "password").send_keys("wrong_password")
driver.find_element(By.ID, "login-button").click()

# Verify error message
error = driver.find_element(By.CSS_SELECTOR, "[data-test='error']")

assert "Username and password do not match" in error.text

print("TEST PASSED: Invalid username shows the correct error.")

driver.quit()