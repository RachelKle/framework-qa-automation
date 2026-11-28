import pytest
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

@pytest.mark.ui
def test_login_exitoso(driver):
    LoginPage(driver).load().login("standard_user", "secret_sauce")
    assert InventoryPage(driver).title() == "Products"

@pytest.mark.ui
def test_login_fallido_muestra_error(driver):
    page = LoginPage(driver).load()
    page.login("usuario_invalido", "clave_incorrecta")
    assert "Username and password do not match" in page.text_of(page.ERROR)
