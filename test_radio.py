from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://demoqa.com/radio-button")

input("Radio button page opened. Press Enter to select Yes...")

yes_button = driver.find_element(By.XPATH, "//label[@for='yesRadio']")

yes_button.click()

input("Yes selected. Press Enter to close...")

driver.quit()