from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

def test_add_remove_cart(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)
    cart = CartPage(page)

    login.navigate()
    login.login("standard_user", "secret_sauce")

    inventory.add_product_to_cart("Sauce Labs Backpack")
    inventory.add_product_to_cart("Sauce Labs Bike Light")
    inventory.add_product_to_cart("Sauce Labs Bolt T-Shirt")

    assert inventory.get_cart_count() == "3"

    cart.open_cart()

    assert cart.get_cart_items() == 3

    cart.remove_product("Sauce Labs Backpack")

    assert cart.get_cart_items() == 2