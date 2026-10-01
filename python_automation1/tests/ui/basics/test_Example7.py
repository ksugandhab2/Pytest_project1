import time

from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://jqueryui.com/tooltip/")
    # page.get_by_title("jQuery UI").click()
    page.get_by_title("jQuery UI").first.click()
    time.sleep(3)

