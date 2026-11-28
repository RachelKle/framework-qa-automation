import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

@pytest.fixture
def logged_in(driver):
    LoginPage(driver).load().login("standard_user", "secret_sauce")
    return InventoryPage(driver)

@pytest.mark.ui
def test_catalogo_muestra_seis_productos(logged_in):
    assert logged_in.item_count() == 6

@pytest.mark.ui
def test_agregar_producto_actualiza_contador(logged_in):
    logged_in.add_backpack()
    assert logged_in.cart_count() == "1"

@pytest.mark.ui
def test_producto_agregado_aparece_en_carrito(logged_in):
    logged_in.add_backpack()
    logged_in.open_cart()
    assert CartPage(driver=logged_in.driver).item_count() == 1
