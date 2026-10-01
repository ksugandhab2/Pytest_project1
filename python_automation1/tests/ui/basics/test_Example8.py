import time

from playwright.sync_api import Page, expect


def test_altTextExample(page: Page) -> None:
    page.goto("https://www.bing.com/")
    page.get_by_alt_text("© India Today").first.click()
    time.sleep(4)