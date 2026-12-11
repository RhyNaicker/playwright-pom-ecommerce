from playwright.sync_api import Page, expect
from pages.login_page import LoginPage
from pages.products_page import ProductsPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage

def test_complete_e2e_shopping_and_logout(page: Page):
    login_page = LoginPage(page)
    products_page = ProductsPage(page)
    cart_page = CartPage(page)
    checkout_page = CheckoutPage(page)

    login_page.navigate()
    expect(page).to_have_title('Swag Labs')

    login_page.login('standard_user', 'secret_sauce')
    expect(products_page.page_title).to_have_text('Products')

    products_page.add_backpack_to_cart()
    expect(products_page.cart_badge).to_have_text('1')

    products_page.open_cart()
    expect(cart_page.item_name).to_have_text('Sauce Labs Backpack')
    cart_page.proceed_to_checkout()

    checkout_page.fill_shipping_info('Rhylen', 'Naicker', '70000')
    expect(checkout_page.subtotal_label).to_contain_text('29.99')

    checkout_page.finish_order()
    expect(checkout_page.complete_header).to_have_text('Thank you for your order!')

    products_page.logout()
    expect(login_page.login_btn).to_be_visible()
