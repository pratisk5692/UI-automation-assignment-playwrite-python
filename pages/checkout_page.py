from pages.base_page import BasePage

class CheckoutPage(BasePage):

    FIRSTNAME = "#first-name"
    LASTNAME = "#last-name"
    POSTAL = "#postal-code"

    CONTINUE = "#continue"
    FINISH = "#finish"

    SUCCESS_MSG = ".complete-header"

    def enter_checkout_details(self, fname, lname, postal):

        self.fill(self.FIRSTNAME, fname)
        self.fill(self.LASTNAME, lname)
        self.fill(self.POSTAL, postal)

    def continue_checkout(self):
        self.click(self.CONTINUE)

    def finish_order(self):
        self.click(self.FINISH)

    def get_success_message(self):
        return self.get_text(self.SUCCESS_MSG)