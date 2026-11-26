from pages.login_page import LoginPage
from pages.products_page import ProductsPage


def test_products_are_displayed(driver):
    driver.get("https://www.saucedemo.com/")

    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")

    products_page = ProductsPage(driver)

    assert products_page.get_page_title() == "Products"

    print("Products page test passed!")
