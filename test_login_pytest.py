
import json
import pytest

from logger_config import get_logger
from config import BASE_URL
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from utils.browser_utils import pause


logger = get_logger(__name__)


def get_login_data():

    with open("test_data.json") as file:
        data = json.load(file)

    return data["login_tests"]


@pytest.mark.parametrize("data", get_login_data())
def test_login(driver, data):

    driver.get(BASE_URL)
    logger.info("Opened SauceDemo website")

    login_page = LoginPage(driver)

    login_page.login(data["username"], data["password"])
    logger.info(
        f"Attempted login with username: {data['username']}"
    )

    pause("Login completed. Press Enter to continue...")

    if data["expected_result"] == "success":

        products_page = ProductsPage(driver)

        page_title = products_page.get_page_title()

        assert page_title == "Products"

        logger.info("Valid login test passed")
        print("VALID LOGIN PASSED")

    else:

        error_message = login_page.get_error_message()

        assert "Username and password do not match" in error_message

        logger.info("Invalid login test passed")
        print(f"INVALID LOGIN PASSED: {data['username']}")
