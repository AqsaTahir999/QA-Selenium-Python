from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/iframe")

input("Page opened. Press Enter to enter the iframe...")

# Switch into iframe
iframe = driver.find_element(By.ID, "mce_0_ifr")
driver.switch_to.frame(iframe)

input("Now inside iframe. Press Enter to type...")

# Find the text area inside iframe
text_area = driver.find_element(By.ID, "tinymce")

text_area.clear()
text_area.send_keys("Selenium is working!")

input("Text entered. Press Enter to leave iframe...")

# Return to main page
driver.switch_to.default_content()

input("Returned to main page. Press Enter to close...")

driver.quit()
