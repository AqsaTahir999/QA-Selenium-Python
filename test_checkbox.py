from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/checkboxes")

input("Website opened. Press Enter to check the checkbox...")

# Find the first checkbox
checkbox = driver.find_elements(By.CSS_SELECTOR, "input[type='checkbox']")[0]

# Check it
if not checkbox.is_selected():
    checkbox.click()

input("Checkbox selected. Press Enter to close...")

driver.quit()