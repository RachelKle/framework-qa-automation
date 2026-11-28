import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

@pytest.mark.ui
def test_checkout_completo(driver):
    LoginPage(driver).load().login("standard_user", "secret_sauce")
    inventory = InventoryPage(driver)
    inventory.add_backpack()
    inventory.open_cart()
    CartPage(driver).checkout()
    checkout = CheckoutPage(driver)
    checkout.enter_customer("Raquel", "Klepache", "3700")
    checkout.finish_order()
    assert checkout.text_of(checkout.COMPLETE_HEADER) == "Thank you for your order!"

@pytest.mark.ui
def test_checkout_sin_nombre_muestra_error(driver):
    LoginPage(driver).load().login("standard_user", "secret_sauce")
    InventoryPage(driver).add_backpack()
    InventoryPage(driver).open_cart()
    CartPage(driver).checkout()
    checkout = CheckoutPage(driver)
    checkout.enter_customer("", "Klepache", "3700")
    assert "First Name is required" in checkout.text_of(checkout.ERROR)
