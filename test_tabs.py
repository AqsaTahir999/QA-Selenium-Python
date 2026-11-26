from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://www.google.com")

input("Google opened. Press Enter to open a new tab...")

driver.switch_to.new_window("tab")

driver.get("https://www.wikipedia.org")

input("Wikipedia opened in a new tab. Press Enter to see window handles...")

print("Open windows:", len(driver.window_handles))

input("Press Enter to close...")

driver.quit()