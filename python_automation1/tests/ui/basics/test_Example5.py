import time

from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user");
    page.get_by_placeholder("Password").fill("secret_sauce");
    time.sleep(4)

