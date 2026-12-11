# Playwright Python POM E-Commerce Test Suite

End-to-end UI test automation framework built with **Python**, **Playwright**, and **Pytest** using the **Page Object Model (POM)** design pattern.

## Project Structure
- pages/: Screen-specific Page Objects (login_page.py, products_page.py, cart_page.py, checkout_page.py)
- tests/: End-to-end test scenarios (test_full_purchase.py)
- pytest.ini: Configured with automatic failure screenshots and self-contained HTML reporting (report.html)
- .github/workflows/ci.yml: Automated GitHub Actions CI pipeline
