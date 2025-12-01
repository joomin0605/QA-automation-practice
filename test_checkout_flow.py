from playwright.sync_api import sync_playwright

def test_checkout_flow():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()

        page.goto("https://www.saucedemo.com/")

        page.fill("#user-name", "standard_user")
        page.fill("#password", "secret_sauce")
        page.click("#login-button")

        page.click("text=Add to cart")

        page.click(".shopping_cart_link")

        page.click("data-test=checkout")

        page.fill("data-test=firstName", "Asd")
        page.fill("data-test=lastName", "Qwe")
        page.fill("data-test=postalCode" , "12345")
        page.click("data-test=continue")

        page.click("data-test=finish")

        complete_header = page.text_content(".complete-header")
        assert "Thank you for your order!" in complete_header

        browser.close()