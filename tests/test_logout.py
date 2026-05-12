from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_logout(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.navigate()
    login.login("standard_user", "secret_sauce")

    inventory.open_menu()
    inventory.logout()

    assert "saucedemo" in page.url