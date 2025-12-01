from playwright.sync_api import sync_playwright

def test_invalid_login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        page.goto("https://www.saucedemo.com/")

        page.fill("#user-name", "wrong_user")
        page.fill("#password", "wrong_pw")
        page.click("#login-button")

        error_text = page.text_content("[data-test='error']")
        assert "Epic sadface" in error_text

        browser.close()