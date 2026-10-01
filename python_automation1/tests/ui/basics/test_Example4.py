import time

from playwright.sync_api import Page, expect


def test_example(page: Page) -> None:
    page.goto("https://www.salesforce.com/form/developer-signup/?d=pb")
    page.get_by_label(" First name ").fill("Surendra");
    page.get_by_label(" Last name ").fill("Jagandam");
    page.get_by_label(" Job title ").fill("QA Engineer");
    # time.sleep(3)


