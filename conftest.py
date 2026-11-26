
import os
import pytest
from selenium import webdriver


@pytest.fixture
def driver(request):

    driver = webdriver.Chrome()
    driver.maximize_window()

    yield driver

    report = getattr(request.node, "rep_call", None)

    if report and report.failed:

        os.makedirs("screenshots", exist_ok=True)

        screenshot_name = os.path.join(
            "screenshots",
            f"{request.node.name}.png"
        )

        saved = driver.save_screenshot(screenshot_name)

        print(f"\nScreenshot saved: {screenshot_name}")
        print(f"Screenshot captured successfully: {saved}")

    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):

    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        item.rep_call = report
