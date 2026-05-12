from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_checkout(page):

    login = LoginPage(page)
    inventory = InventoryPage(page)
    cart = CartPage(page)
    checkout = CheckoutPage(page)

    login.navigate()
    login.login("standard_user", "secret_sauce")

    inventory.add_product_to_cart("Sauce Labs Backpack")

    cart.open_cart()
    cart.checkout()

    checkout.enter_checkout_details("Pratibha", "QA", "440001")

    checkout.continue_checkout()
    checkout.finish_order()

    assert "Thank you for your order!" in checkout.get_success_message()