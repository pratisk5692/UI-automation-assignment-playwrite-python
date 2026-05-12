from pages.base_page import BasePage

class CartPage(BasePage):

    CART_LINK = ".shopping_cart_link"
    CART_ITEMS = ".cart_item"
    CHECKOUT_BTN = "#checkout"

    def open_cart(self):
        self.click(self.CART_LINK)

    def get_cart_items(self):
        return self.page.locator(self.CART_ITEMS).count()

    def remove_product(self, product_name):

        remove_btn = self.page.locator(
            f"xpath=//div[text()='{product_name}']/ancestor::div[@class='cart_item']//button"
        )

        remove_btn.click()

    def checkout(self):
        self.click(self.CHECKOUT_BTN)