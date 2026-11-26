from selenium import webdriver

driver = webdriver.Chrome()

driver.get("https://www.google.com")

input("Google opened. Press Enter to open Wikipedia...")

driver.switch_to.new_window("tab")
driver.get("https://www.wikipedia.org")

input("Wikipedia opened. Press Enter to switch back to Google...")

windows = driver.window_handles

driver.switch_to.window(windows[0])

print("Current page title:", driver.title)

input("You should now be back on Google. Press Enter to close...")

driver.quit()