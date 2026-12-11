from playwright.sync_api import Page

class CheckoutPage:
    def __init__(self, page: Page):
        self.page = page
        self.first_name_input = page.locator('[data-test="firstName"]')
        self.last_name_input = page.locator('[data-test="lastName"]')
        self.postal_code_input = page.locator('[data-test="postalCode"]')
        self.continue_btn = page.locator('[data-test="continue"]')
        self.subtotal_label = page.locator('[data-test="subtotal-label"]')
        self.finish_btn = page.locator('[data-test="finish"]')
        self.complete_header = page.locator('[data-test="complete-header"]')

    def fill_shipping_info(self, fname: str, lname: str, zip_code: str):
        self.first_name_input.fill(fname)
        self.last_name_input.fill(lname)
        self.postal_code_input.fill(zip_code)
        self.continue_btn.click()

    def finish_order(self):
        self.finish_btn.click()
