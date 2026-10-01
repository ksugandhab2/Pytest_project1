import time

from playwright.sync_api import Page, expect

def test_captureTextFromElement(page: Page):

    page.goto("https://makemytrip.com/")
    page.locator(".commonModal__close").click()
    page.get_by_role("img", name="minimize").click()
    page.locator(".coachmark").click()
    value = page.get_by_role("button", name="Flight Tracker").inner_text()
    print("object text is : ", value)





