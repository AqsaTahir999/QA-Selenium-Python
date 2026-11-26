from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.google.com")

input("Google opened. Press Enter to take screenshot...")

driver.save_screenshot("google_homepage.png")

print("Screenshot saved successfully.")

input("Press Enter to close...")

driver.quit()
