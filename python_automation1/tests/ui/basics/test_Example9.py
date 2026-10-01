import time

from playwright.sync_api import Page, expect


def test_dataTestIdExample(page: Page) -> None:
    page.goto("https://www.emirates.com/in/english/book/?utm_source=")
    page.get_by_test_id("combobox_Departure airport").click()
    time.sleep(4)
