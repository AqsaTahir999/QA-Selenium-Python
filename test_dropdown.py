from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

driver = webdriver.Chrome()

driver.get("https://the-internet.herokuapp.com/dropdown")

input("Dropdown page opened. Press Enter to select Option 2...")

dropdown = Select(
    driver.find_element(By.ID, "dropdown")
)

dropdown.select_by_visible_text("Option 2")

input("Option 2 selected. Press Enter to close...")

driver.quit()