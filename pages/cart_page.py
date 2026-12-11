from playwright.sync_api import Page

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.item_name = page.locator('.cart_item .inventory_item_name')
        self.checkout_btn = page.locator('[data-test="checkout"]')

    def proceed_to_checkout(self):
        self.checkout_btn.click()
