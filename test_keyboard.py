from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

driver = webdriver.Chrome()

driver.get("https://www.google.com")

input("Google opened. Press Enter to type...")

search_box = driver.find_element(By.NAME, "q")

search_box.send_keys("Selenium Python")

input("Text entered. Press Enter to press ENTER key...")

search_box.send_keys(Keys.ENTER)

input("Search completed. Press Enter to close...")

driver.quit()
