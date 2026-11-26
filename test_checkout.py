
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage


def test_complete_checkout(driver):
    driver.get("https://www.saucedemo.com/")

    # Login

    
    login_page = LoginPage(driver)
    login_page.login("standard_user", "secret_sauce")

    # Add product to cart
    products_page = ProductsPage(driver)
    products_page.add_backpack_to_cart()
    products_page.open_cart()

    # Open checkout
    cart_page = CartPage(driver)
    cart_page.click_checkout()

    # Enter customer details
    checkout_page = CheckoutPage(driver)
    checkout_page.enter_customer_details(
        "John",
        "Smith",
        "54000"
    )

    checkout_page.click_continue()
    checkout_page.click_finish()

    # Verify order confirmation
    message = checkout_page.get_confirmation_message()
    assert message == "Thank you for your order!"

    print("Checkout test passed!")
