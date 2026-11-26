from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.google.com")

input("Google opened. Press Enter to go to Wikipedia...")

driver.get("https://www.wikipedia.org")

input("Wikipedia opened. Press Enter to go back...")

driver.back()

input("Back completed. Press Enter to go forward...")

driver.forward()

input("Forward completed. Press Enter to refresh...")

driver.refresh()

input("Refresh completed. Press Enter to close...")

driver.quit()