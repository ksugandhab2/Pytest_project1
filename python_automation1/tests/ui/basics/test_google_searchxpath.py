import time

from playwright.sync_api import Page

def test_google_searchxpath(page:Page):
    page.goto("https://www.saucedemo.com/")

    login_cred=page.locators("#login_credentials")

    text = login_cred.inner_text()

    print("Login credentials:")
    print(text)

    assert text

    time.sleep(6)