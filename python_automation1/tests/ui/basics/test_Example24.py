import re
import time

from playwright.sync_api import Page, expect

def test_HandleDropDown(page: Page):
    page.goto("https://www.salesforce.com/form/developer-signup/?d=pb")
    # page.get_by_label("Country/Region").select_option("United States")
    # time.sleep(1)
    # page.get_by_role("combobox", name="Country/Region").select_option("India")
    # time.sleep(1)
    # page.get_by_role("combobox", name="Country/Region").select_option(value="DZ")
    # time.sleep(1)
    # page.locator("//select[@name='CompanyCountry']").select_option(index=9)
    # time.sleep(1)
    # page.locator("//select[@name='CompanyCountry']").select_option("Aruba")
    time.sleep(1)
    dropdownOptions = page.get_by_role("combobox", name="Country/Region").get_by_role("option").all_text_contents()
    print("Total dropdown options are :", len(dropdownOptions))
    for option in dropdownOptions:
        print(option)











