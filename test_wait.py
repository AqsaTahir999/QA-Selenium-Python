from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

driver.get("https://www.saucedemo.com/")

# Login
driver.find_element(By.ID, "user-name").send_keys("standard_user")
driver.find_element(By.ID, "password").send_keys("secret_sauce")
driver.find_element(By.ID, "login-button").click()

# Create explicit wait
wait = WebDriverWait(driver, 10)

# Wait for Products page title
products = wait.until(
    EC.visibility_of_element_located((By.CLASS_NAME, "title"))
)

# Verify
assert products.text == "Products"

print("TEST PASSED: Products page is displayed.")

driver.quit()