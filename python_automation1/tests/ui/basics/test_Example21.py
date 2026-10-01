import time

from playwright.sync_api import Page, expect

def test_hardAssertions(page: Page):
    page.goto("https://www.saucedemo.com/")
    # llets use getByRole builtin locator for username and password fields

    # page.get_by_role("textbox", name="Password").fill("secret_sauce")
    # page.get_by_role("textbox", name="Username").fill("standard_user")
    value = page.locator("#user-name").get_attribute("placeholder")
    print("attribute for username field is :", value)

    expect(page.locator("#user-name")).to_have_attribute("placeholder", "Username")




    time.sleep(4)
    # while u r creating a program just add above entering the username check whether that field is visible or not and also whethjer itis editable or not



