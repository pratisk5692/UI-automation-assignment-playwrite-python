from pages.base_page import BasePage

class InventoryPage(BasePage):

    PRODUCT_LIST = ".inventory_item"
    SORT_DROPDOWN = ".product_sort_container"
    CART_BADGE = ".shopping_cart_badge"
    MENU_BTN = "#react-burger-menu-btn"
    LOGOUT_LINK = "#logout_sidebar_link"

    def is_products_displayed(self):
        return self.page.locator(self.PRODUCT_LIST).count() > 0

    def sort_products(self, option):
        self.page.select_option(self.SORT_DROPDOWN, option)

    def add_product_to_cart(self, product_name):

        add_btn = self.page.locator(
            f"xpath=//div[text()='{product_name}']/ancestor::div[@class='inventory_item']//button"
        )

        add_btn.click()

    def get_cart_count(self):
        return self.get_text(self.CART_BADGE)

    def open_menu(self):
        self.click(self.MENU_BTN)

    def logout(self):
        self.click(self.LOGOUT_LINK)