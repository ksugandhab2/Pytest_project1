import time

from playwright.sync_api import Page, expect


def test_XpathExample(page: Page) -> None:
    page.goto("https://www.saucedemo.com/")
    page.locator("//html/body/div/div/div[2]/div[1]/div/div/form/div[1]/input").fill("srendra");
    page.locator("//input[@Placeholder='Password']").fill("123");
    page.locator("//input[@data-test='login-button']").click()
    time.sleep(3)