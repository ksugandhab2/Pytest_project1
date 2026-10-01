import re
import time

from playwright.sync_api import Page, expect

def test_has_title(page: Page):
    page.goto("https://www.bing.com/account/general?ru")
    expect(page.get_by_role("checkbox", name="Search Suggestions")).to_be_checked()
    # page.get_by_role("checkbox", name="Search Suggestions").uncheck()
    page.locator("#enAS").uncheck()
    time.sleep(2)
    expect(page.get_by_role("checkbox", name="Search Suggestions")).not_to_be_checked()
    # page.get_by_role("checkbox", name="Search Suggestions").check()
    page.locator("#enAS").check()
    time.sleep(2)
    expect(page.get_by_role("checkbox", name="Search Suggestions")).to_be_checked()



