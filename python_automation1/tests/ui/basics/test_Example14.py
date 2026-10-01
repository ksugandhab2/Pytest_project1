import time

from playwright.sync_api import Page, expect

def test_handleShadowElement(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")
    expect(page).to_have_title("Surendra Jagandam")
    expect(page).to_have_url("https://www.saucedemo.com/")
    expect(page).not_to_have_url("lebyy.com")
    expect(page).not_to_have_title("surendra jaganadam")