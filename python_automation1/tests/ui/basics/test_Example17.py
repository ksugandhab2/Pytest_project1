import time

from playwright.sync_api import Page, expect

def test_hardAssertions(page: Page):
    page.goto("https://www.saucedemo.com/")
    # llets use getByRole builtin locator for username and password fields

    # page.get_by_role("textbox", name="Password").fill("secret_sauce")
    # page.get_by_role("textbox", name="Username").fill("standard_user")
    page.locator("#user-name").clear()
    page.locator("#user-name").fill("surendra")

    page.locator("//input[@Placeholder='Password']").fill("1234")
    time.sleep(4)
    # while u r creating a program just add above entering the username check whether that field is visible or not and also whethjer itis editable or not



