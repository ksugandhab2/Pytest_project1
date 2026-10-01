import time

from playwright.sync_api import Page,expect

def test_checkbox(page:Page):
    page.goto("https://www.bing.com/account/general")
    page.get_by_role("checkbox",name="Search suggestions").uncheck()
    time.sleep(2)
    page.get_by_role("checkbox",name="Search suggestions").check()
    time.sleep(2)
