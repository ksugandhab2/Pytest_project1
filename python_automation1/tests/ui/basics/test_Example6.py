import time

from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://www.salesforce.com/form/developer-signup/?d=pb")
    page.get_by_text("Sign Me Up").click();
    time.sleep(4)
