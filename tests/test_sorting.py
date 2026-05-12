from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage

def test_sorting(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)

    login.navigate()
    login.login("standard_user", "secret_sauce")

    inventory.sort_products("az")
    inventory.sort_products("za")
    inventory.sort_products("lohi")
    inventory.sort_products("hilo")

    assert inventory.is_products_displayed()