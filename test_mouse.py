from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/hovers")

input("Website opened. Press Enter to start...")

# Find first user image
user = driver.find_elements(By.CLASS_NAME, "figure")[0]

# Move mouse over it
ActionChains(driver).move_to_element(user).perform()

input("Mouse is now hovering over the image. Press Enter to close...")

driver.quit()