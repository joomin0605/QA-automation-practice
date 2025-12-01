from playwright.sync_api import sync_playwright

def test_add_and_remove_item_from_cart():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")

        page.click("text=Add to cart")

        page.click(".shopping_cart_link")

        cart_item_before = page.locator(".cart_item").count()
        assert cart_item_before == 1

        page.click("text=Remove")

        cart_item_after = page.locator(".cart_item").count()
        assert cart_item_after == 0

        browser.close()