from playwright.sync_api import sync_playwright

def test_add_item_to_cart():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")

        page.click("text=Add to cart")

        page.click(".shopping_cart_link")

        title = page.text_content(".title")
        assert "Your Cart" in title

        cart_items = page.locator(".cart_item").count()
        assert cart_items > 0

        browser.close()