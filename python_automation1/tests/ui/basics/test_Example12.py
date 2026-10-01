import time

from playwright.sync_api import Page, expect

def test_handleShadowElement(page: Page) -> None:
    page.goto("https://developer.salesforce.com/")
    # page.get_by_text("Try for free").last.click()
    page.locator('hgf-button', has_text="Try for Free").last.click()
    
    time.sleep(5)



