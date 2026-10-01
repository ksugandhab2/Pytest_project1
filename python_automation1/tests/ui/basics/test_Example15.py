import time

from playwright.sync_api import Page, expect

def test_hardAssertions(page: Page) -> None:
    # page.goto("https://www.bing.com/account/general?ru")
    # expect(page.locator("#enAS")).to_be_checked()

    page.goto("https://www.saucedemo.com/")
    # expect(page.locator("#login-button")).to_be_enabled()
    # expect(page.locator("#user-name")).to_be_visible()
    # expect(page.locator("#user-name")).to_be_editable()

    # expect(page.locator("#login-button")).to_have_text("Login")
    # expect(page.locator("#login-button")).to_contain_text("Log")

    page.locator("//html/body/div/div/div[2]/div[1]/div/div/form/div[1]/input").fill("standard_user");
    page.locator("//input[@Placeholder='Password']").fill("secret_sauce");
    page.locator("//input[@data-test='login-button']").click()
    time.sleep(3)

    expect(page.locator(".inventory_item")).to_have_count(69)

