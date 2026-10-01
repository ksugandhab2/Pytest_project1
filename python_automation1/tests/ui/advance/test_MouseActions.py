import re
import time

from playwright.sync_api import Page, expect


def test_MouseActions(page: Page):
    page.goto("https://www.saucedemo.com/")
    # page.locator("#login-button").dblclick()

    #lets perform right click on login button
    # page.locator("#login-button").click(button="right")

    #lets click on top left cornor of login button
    # page.locator("#login-button").click(position={"x": 0, "y": 0})

    #press chracters sequentially with mouse
    # page.locator("#user-name").click()
    # page.locator("#user-name").press_sequentially("surendra")

    # press sequentially with delay
    page.locator("#user-name").click()
    page.locator("#user-name").press_sequentially("surendra", delay=500)

    time.sleep(3)

