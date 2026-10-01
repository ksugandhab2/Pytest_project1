import time

from playwright.sync_api import Page,expect


def test_example_css(page:Page)->None:
    page.goto("https://www.saucedemo.com/")
    page.locator("#user-name").fill("standard_user")
    page.locator("input#password").fill("secret_sauce")
    page.locator(".submit-button").click()

    time.sleep(3)
