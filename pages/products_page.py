from playwright.sync_api import Page

class ProductsPage:
    def __init__(self, page: Page):
        self.page = page
        self.page_title = page.locator('.title')
        self.add_backpack_btn = page.locator('[data-test="add-to-cart-sauce-labs-backpack"]')
        self.cart_badge = page.locator('[data-test="shopping-cart-badge"]')
        self.cart_link = page.locator('[data-test="shopping-cart-link"]')
        self.open_menu_btn = page.get_by_role('button', name='Open Menu')
        self.logout_link = page.locator('[data-test="logout-sidebar-link"]')

    def add_backpack_to_cart(self):
        self.add_backpack_btn.click()

    def open_cart(self):
        self.cart_link.click()

    def logout(self):
        self.open_menu_btn.click()
        self.logout_link.click()
