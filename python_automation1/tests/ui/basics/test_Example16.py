import time

from playwright.sync_api import Page, expect

def test_BrowserNavigations(page: Page):
    page.goto("https://lebyy.com/")
    page.get_by_text("Services").click()
    time.sleep(3)
    page.go_back()
    time.sleep(3)
    page.go_forward()
    time.sleep(3)
    page.reload()
    time.sleep(3)


