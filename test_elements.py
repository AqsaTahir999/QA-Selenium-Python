from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

# Keep browser open so you can watch
input("Browser is open. Press Enter to start automation...")

# Enter username
username = driver.find_element(By.ID, "user-name")
username.send_keys("standard_user")

input("Username entered. Press Enter to continue...")

# Enter password
password = driver.find_element(By.ID, "password")
password.send_keys("secret_sauce")



input("Password entered. Press Enter to continue...")

# Click Login
login_button = driver.find_element(By.ID, "login-button")
login_button.click()

input("Login clicked. Press Enter to close browser...")

driver.quit()