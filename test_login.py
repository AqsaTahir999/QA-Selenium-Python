import json
import pytest

from config import BASE_URL
from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def get_login_data():

    with open("test_data.json") as file:
        data = json.load(file)

    return data["login_tests"]


@pytest.mark.parametrize("data", get_login_data())
def test_login(driver, data):

    driver.get(BASE_URL)

    login_page = LoginPage(driver)

    login_page.login(data["username"], data["password"])

    input("Login completed. Press Enter to continue...")

    if data["expected_result"] == "success":

        products_page = ProductsPage(driver)

        page_title = products_page.get_page_title()

        assert page_title == "Products"

        print("VALID LOGIN PASSED")

    else:

        error_message = login_page.get_error_message()

        assert "Username and password do not match" in error_message

        print(f"INVALID LOGIN PASSED: {data['username']}")
        