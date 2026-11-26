from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome()

driver.get("https://testautomationpractice.blogspot.com/")

input("Website opened. Press Enter to double-click...")

button = driver.find_element(By.XPATH, "//button[contains(text(),'Copy')]")

ActionChains(driver).double_click(button).perform()

input("Double-click completed. Press Enter to close...")

driver.quit()