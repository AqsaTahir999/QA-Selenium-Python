
import time
from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait

driver = webdriver.Chrome()

driver.get("https://afohs.devmine.co/login")

input("Log in and open Dashboard. Then press ENTER here...")

print("\nMeasuring Dashboard performance...")

start = time.perf_counter()

driver.refresh()

WebDriverWait(driver, 30).until(
    lambda d: d.execute_script(
        "return document.readyState"
    ) == "complete"
)

end = time.perf_counter()

print("\n===== DASHBOARD PERFORMANCE =====")
print("URL:", driver.current_url)
print("Dashboard loading time:",
      round(end - start, 3), "seconds")

input("Press ENTER to close...")
driver.quit()
